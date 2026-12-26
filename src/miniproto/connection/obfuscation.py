"""Telegram's optional 64-byte transport preamble and continuous duplex stream transforms."""

from __future__ import annotations

import hashlib
import secrets
from collections.abc import Callable
from typing import TYPE_CHECKING
from urllib.parse import parse_qs, urlsplit

from miniproto.connection.transport import ConnectionEndpoint, TransportError
from miniproto.crypto.native import aes_256_ctr_crypt

if TYPE_CHECKING:
    from miniproto.config import TransportConfig

_EXCLUDED_PREFIXES = frozenset(
    {
        b"\xdd" * 4,
        b"\xee" * 4,
        b"\xef" * 4,
        b"\x16\x03\x01\x02",
        b"HEAD",
        b"POST",
        b"GET ",
        b"OPTI",
        b"PUT ",
        b"DELE",
        b"CONN",
        b"TRAC",
        b"PATC",
    }
)


def mtproxy_address(url: str) -> tuple[ConnectionEndpoint, bytes]:
    """Validate an explicit MTProxy URL without including its secret in diagnostics

    Args:
        url: Proxy location in ``mtproxy://host:port?secret=HEX`` form.
    """
    try:
        parts = urlsplit(url)
        params = parse_qs(parts.query, strict_parsing=True, keep_blank_values=True, max_num_fields=2)
        if (
            parts.scheme != "mtproxy"
            or not parts.hostname
            or parts.port is None
            or parts.username is not None
            or parts.path not in ("", "/")
            or parts.fragment
            or params.keys() != {"secret"}
            or len(params["secret"]) != 1
        ):
            raise ValueError
        value = params["secret"][0]
        if len(value) not in (32, 34) or not value.isalnum():
            raise ValueError
        secret = bytes.fromhex(value)
        if len(secret) == 17 and secret[0] != 0xDD:
            raise ValueError
        return ConnectionEndpoint(parts.hostname, parts.port), secret
    except (ValueError, UnicodeError):
        raise TransportError("MTProxy requires a host, port and a 16-byte or dd-prefixed hexadecimal secret") from None


def _stream(key: bytes, iv: bytes) -> Callable[[bytes], bytes]:
    """Create one continuous AES-CTR transform backed by the installed crypto library

    Args:
        key: Direction-specific 32-byte transport key.
        iv: Direction-specific 16-byte initial counter.
    """
    try:
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    except ImportError:
        # Intel macOS uses the bundled implementation, preserve partial blocks across short reads
        initial = int.from_bytes(iv, "big")
        position = 0

        def update(data: bytes) -> bytes:
            """Apply this direction's next byte range through the bundled AES-CTR implementation

            Args:
                data: Arbitrary stream fragment beginning at the current byte position.
            """
            nonlocal position
            offset, prefix = divmod(position, 16)
            counter = ((initial + offset) % (1 << 128)).to_bytes(16, "big")
            result = aes_256_ctr_crypt(bytes(prefix) + data if prefix else data, key, counter)
            position += len(data)
            return result[prefix:]

        return update
    return Cipher(algorithms.AES256(key), modes.CTR(iv)).encryptor().update


class ObfuscatedStream:
    """Hold only the independent transforms and public preamble for one connection."""

    __slots__ = ("decrypt", "encrypt", "preamble")

    def __init__(self, endpoint: ConnectionEndpoint, config: TransportConfig, tag: bytes) -> None:
        """Initialize stream state once per connection, never reusing counters across reconnects

        Args:
            endpoint: Telegram datacenter and optional per-route obfuscation secret.
            config: Transport settings, possibly containing the MTProxy URL.
            tag: Abridged, intermediate or padded intermediate framing identifier.
        """
        if tag not in (b"\xef", b"\xee" * 4, b"\xdd" * 4):
            raise TransportError("unsupported obfuscated framing mode")
        secret = endpoint.secret
        proxy = config.proxy
        via_proxy = proxy is not None and proxy.lower().startswith("mtproxy://")
        if proxy is not None and via_proxy:
            _, secret = mtproxy_address(proxy)
        if secret is not None:
            if len(secret) == 17 and secret[0] == 0xDD and tag == b"\xdd" * 4:
                secret = secret[1:]
            if len(secret) != 16:
                raise TransportError("unsupported Telegram transport secret or framing mode")
        while True:
            seed = secrets.token_bytes(64)
            if seed[0] != 0xEF and seed[:4] not in _EXCLUDED_PREFIXES and seed[4:8] != bytes(4):
                break
        header = bytearray(seed)
        header[56:60] = tag * (4 // len(tag))
        if via_proxy:
            if endpoint.dc_id is None:
                raise TransportError("MTProxy requires a logical Telegram datacenter ID")
            dc_id = endpoint.dc_id + (10000 if endpoint.test_mode else 0)
            if dc_id > 32767:
                raise TransportError("MTProxy datacenter ID is out of range")
            header[60:62] = (-dc_id if endpoint.media_only else dc_id).to_bytes(2, "little", signed=True)
        tx, rx = seed[8:56], seed[8:56][::-1]
        outgoing, incoming = tx[:32], rx[:32]
        if secret is not None:
            outgoing = hashlib.sha256(outgoing + secret).digest()
            incoming = hashlib.sha256(incoming + secret).digest()
        self.encrypt = _stream(outgoing, tx[32:])
        self.decrypt = _stream(incoming, rx[32:])
        self.preamble = seed[:56] + self.encrypt(bytes(header))[56:]
