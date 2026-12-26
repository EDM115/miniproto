"""Bootstrap and persist the MTProto authorization key for a session."""

from __future__ import annotations

import base64
import time
from dataclasses import replace
from functools import cache

from miniproto.auth.dc import default_dc_options, select_dc_option
from miniproto.auth.key_exchange import AuthKeyExchange, RSAKey
from miniproto.config import ClientConfig
from miniproto.connection.transport import ConnectionEndpoint, Transport, open_transport
from miniproto.crypto.mtproto import auth_key_id
from miniproto.invoke import load_session_record
from miniproto.mtproto.codec import decode_unencrypted_message, encode_unencrypted_message
from miniproto.mtproto.state import _next_client_msg_id
from miniproto.session.cache import _load_without_peers
from miniproto.session.models import AuthKey
from miniproto.session.storage import SessionStorage

_PRODUCTION_RSA_PUBLIC_KEYS = (
    """-----BEGIN RSA PUBLIC KEY-----
MIIBCgKCAQEA6LszBcC1LGzyr992NzE0ieY+BSaOW622Aa9Bd4ZHLl+TuFQ4lo4g
5nKaMBwK/BIb9xUfg0Q29/2mgIR6Zr9krM7HjuIcCzFvDtr+L0GQjae9H0pRB2OO
62cECs5HKhT5DZ98K33vmWiLowc621dQuwKWSQKjWf50XYFw42h21P2KXUGyp2y/
+aEyZ+uVgLLQbRA1dEjSDZ2iGRy12Mk5gpYc397aYp438fsJoHIgJ2lgMv5h7WY9
t6N/byY9Nw9p21Og3AoXSL2q/2IJ1WRUhebgAdGVMlV1fkuOQoEzR7EdpqtQD9Cs
5+bfo3Nhmcyvk5ftB0WkJ9z6bNZ7yxrP8wIDAQAB
-----END RSA PUBLIC KEY-----""",
)

_TEST_RSA_PUBLIC_KEYS = (
    """-----BEGIN RSA PUBLIC KEY-----
MIIBCgKCAQEAyMEdY1aR+sCR3ZSJrtztKTKqigvO/vBfqACJLZtS7QMgCGXJ6XIR
yy7mx66W0/sOFa7/1mAZtEoIokDP3ShoqF4fVNb6XeqgQfaUHd8wJpDWHcR2OFwv
plUUI1PLTktZ9uW2WE23b+ixNwJjJGwBDJPQEQFBE+vfmH0JP503wr5INS1poWg/
j25sIWeYPHYeOrFp/eXaqhISP6G+q2IeTaWTXpwZj4LzXq5YOpk4bYEQ6mvRq7D1
aHWfYmlEGepfaYR8Q0YqvvhYtMte3ITnuSJs171+GDqpdKcSwHnd6FudwGO4pcCO
j4WcDuXc2CTHgH8gFTNhp/Y8/SpDOhvn9QIDAQAB
-----END RSA PUBLIC KEY-----""",
)


class UnencryptedAuthKeyTransport:
    """Exchange unencrypted MTProto authorization packets over one transport.

    Args:
        endpoint: Telegram data-center address to contact.
        config: Client transport configuration used when opening the connection.
    """

    def __init__(self, endpoint: ConnectionEndpoint, config: ClientConfig) -> None:
        """Store connection details and defer opening the transport until first use.

        Args:
            endpoint: Telegram data-center address to contact.
            config: Transport configuration used to open the connection.
        """
        self.endpoint = endpoint
        self.config = config
        self._transport: Transport | None = None
        self._last_msg_id = 0
        self._last_server_msg_id = 0

    async def send_unencrypted(self, body: bytes) -> bytes:
        """Send one unencrypted MTProto body and return its response body.

        Args:
            body: Serialized MTProto authorization request.

        Returns:
            The decoded unencrypted response body.

        Raises:
            ConnectionError: If the server sends a quick ACK instead of a response packet.
            ValueError: If the response is malformed, replayed or has an invalid server response ID.
        """
        if self._transport is None:
            self._transport = await open_transport(self.endpoint, self.config.transport)
        msg_id = self._next_msg_id()
        await self._transport.send(encode_unencrypted_message(msg_id, body))
        packet = await self._transport.recv()
        if not isinstance(packet, bytes):
            raise ConnectionError("unexpected quick ACK during unencrypted auth exchange")
        response = decode_unencrypted_message(packet)
        # A handshake has exactly one outstanding request and no unsolicited messages
        if response.msg_id % 4 != 1 or response.msg_id <= self._last_server_msg_id:
            raise ValueError("invalid or repeated authorization response msg_id")
        self._last_server_msg_id = response.msg_id
        return bytes(response.body)

    async def close(self) -> None:
        """Close any open transport and allow a later call to reconnect."""
        transport = self._transport
        self._transport = None
        self._last_server_msg_id = 0
        if transport is not None:
            await transport.close()

    def _next_msg_id(self) -> int:
        """Return a monotonically increasing, four-byte-aligned MTProto message ID."""
        self._last_msg_id = _next_client_msg_id(time.time(), self._last_msg_id)
        return self._last_msg_id


async def ensure_auth_key(config: ClientConfig, storage: SessionStorage) -> None:
    """Preserve an existing MTProto key or create and store one with DC options.

    An existing key is retained without contacting Telegram to check its validity. When no key is present, perform the unencrypted authorization-key exchange, then atomically store its key, salt, server-time offset and selected data-center options.

    Args:
        config: Client configuration, including target DC and test-mode selection.
        storage: Mutable session store to inspect and update.

    Raises:
        ValueError: If the configured DC or Telegram key-exchange response is invalid.
        ConnectionError: If the unencrypted exchange receives an unexpected quick ACK.
    """
    record = load_session_record(await _load_without_peers(storage), config.dc_id)
    dc_options = record.dc_options or default_dc_options(test_mode=config.test_mode)
    dc_id = record.dc_id or config.dc_id
    if record.auth_key is not None and record.auth_key.dc_id == dc_id:
        if record.dc_options:
            return

        def persist_options(payload):
            """Add fallback DC options without overwriting a concurrent update.

            Args:
                payload: Latest stored session mapping supplied by ``storage.mutate``.
            """
            current = load_session_record(payload, config.dc_id)
            if current.dc_options:
                return current
            return replace(current, dc_options=dc_options)

        await storage.mutate(persist_options)
        return
    option = select_dc_option(
        dc_options, dc_id, prefer_ipv6=bool(record.metadata.get("force_try_ipv6")), transport=config.transport
    )
    transport = UnencryptedAuthKeyTransport(ConnectionEndpoint.from_dc(option, test_mode=config.test_mode), config)
    try:
        result = await AuthKeyExchange(
            transport,
            dc_id=dc_id,
            media_only=option.media_only and not option.cdn,
            rsa_keys=telegram_rsa_public_keys(test_mode=config.test_mode),
            test_mode=config.test_mode,
        ).create_auth_key()
        created_at = time.time()
    finally:
        await transport.close()

    def persist_auth(payload):
        """Persist the completed exchange while retaining concurrent session data.

        Args:
            payload: Latest stored session mapping supplied by ``storage.mutate``.
        """
        current = load_session_record(payload, config.dc_id)
        if (current.dc_id or config.dc_id) != dc_id:
            raise ValueError("active datacenter changed during auth key exchange")
        if current.auth_key is not None and current.auth_key.dc_id == result.dc_id:
            return current
        metadata = dict(current.metadata)
        metadata["auth_key_created_at"] = created_at
        metadata["server_salt"] = result.server_salt
        metadata["time_offset"] = result.time_offset
        return replace(
            current,
            dc_id=result.dc_id,
            auth_key=AuthKey(
                dc_id=result.dc_id,
                key=result.auth_key,
                key_id=int.from_bytes(auth_key_id(result.auth_key), "little", signed=False),
            ),
            dc_options=current.dc_options or dc_options,
            metadata=metadata,
        )

    await storage.mutate(persist_auth)


@cache
def telegram_rsa_public_keys(*, test_mode: bool) -> tuple[RSAKey, ...]:
    """Return Telegram's trusted RSA public keys for the selected environment.

    Args:
        test_mode: Select Telegram's test-server keys instead of production keys.

    Returns:
        Parsed public keys whose fingerprints may be advertised by Telegram.
    """
    return tuple(rsa_key_from_pem(pem) for pem in (_TEST_RSA_PUBLIC_KEYS if test_mode else _PRODUCTION_RSA_PUBLIC_KEYS))


def rsa_key_from_pem(pem: str) -> RSAKey:
    """Parse the minimal PKCS#1 RSA public-key DER payload embedded in ``pem``.

    Args:
        pem: ASCII PEM text containing an RSA public-key DER payload.

    Raises:
        ValueError: If the DER is malformed or the key is unsuitable for Telegram's 2048-bit RSA_PAD.
    """
    lines = [line.strip() for line in pem.splitlines() if line and "-----" not in line]
    der = base64.b64decode("".join(lines), validate=True)
    sequence, offset = _read_tag(der, 0, 0x30)
    if offset + len(sequence) != len(der):
        raise ValueError("RSA public key has trailing DER data")
    modulus, offset = _read_integer(sequence, 0)
    exponent, offset = _read_integer(sequence, offset)
    if offset != len(sequence):
        raise ValueError("RSA public key has trailing DER data")
    if modulus.bit_length() != 2048 or modulus % 2 == 0:
        raise ValueError("Telegram RSA public key must have an odd 2048-bit modulus")
    if not 1 < exponent < modulus or exponent % 2 == 0:
        raise ValueError("invalid Telegram RSA public exponent")
    return RSAKey(modulus=modulus, exponent=exponent)


def _read_tag(data: bytes, offset: int, expected_tag: int) -> tuple[bytes, int]:
    """Read a DER TLV value and return its content with its content offset.

    Args:
        data: Complete DER byte sequence being parsed.
        offset: Byte offset of the expected tag.
        expected_tag: ASN.1 tag byte required at ``offset``.
    """
    if offset >= len(data) or data[offset] != expected_tag:
        raise ValueError("unexpected DER tag in RSA public key")
    length, content_offset = _read_length(data, offset + 1)
    end = content_offset + length
    if end > len(data):
        raise ValueError("DER length exceeds RSA public key data")
    return data[content_offset:end], content_offset


def _read_integer(data: bytes, offset: int) -> tuple[int, int]:
    """Read one positive DER INTEGER and the offset following its content.

    Args:
        data: Complete DER byte sequence being parsed.
        offset: Byte offset of the INTEGER tag.
    """
    value, content_offset = _read_tag(data, offset, 0x02)
    if not value or value[0] & 0x80 or (value[0] == 0 and (len(value) == 1 or value[1] < 0x80)):
        raise ValueError("expected a positive, minimally encoded RSA integer")
    next_offset = content_offset + len(value)
    return int.from_bytes(value, "big", signed=False), next_offset


def _read_length(data: bytes, offset: int) -> tuple[int, int]:
    """Decode a bounded DER definite-length field at ``offset``.

    Args:
        data: Complete DER byte sequence being parsed.
        offset: Byte offset of the first DER length octet.
    """
    if offset >= len(data):
        raise ValueError("missing DER length")
    first = data[offset]
    offset += 1
    if first < 0x80:
        return first, offset
    size = first & 0x7F
    if size == 0 or size > 4 or offset + size > len(data):
        raise ValueError("unsupported DER length")
    if data[offset] == 0 or (size == 1 and data[offset] < 0x80):
        raise ValueError("non-minimal DER length")
    return int.from_bytes(data[offset : offset + size], "big", signed=False), offset + size


__all__ = ["UnencryptedAuthKeyTransport", "ensure_auth_key", "telegram_rsa_public_keys"]
