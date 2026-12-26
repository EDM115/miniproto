"""RAM-only temporary authorization keys for Telegram cloud sessions."""

from __future__ import annotations

import asyncio
import secrets
import time
from contextlib import suppress

from miniproto.auth.bootstrap import UnencryptedAuthKeyTransport, telegram_rsa_public_keys
from miniproto.auth.key_exchange import AuthKeyExchange, AuthKeyExchangeResult
from miniproto.config import ClientConfig
from miniproto.connection.sender import MTProtoSender
from miniproto.connection.transport import ConnectionEndpoint, TransportError
from miniproto.errors import AuthKeyRegenerationRequired, ProtocolValidationError, RpcError
from miniproto.mtproto.state import MTProtoState
from miniproto.observability import record_metric
from miniproto.session.models import DCOption


class _RejectedPermanentKey(AuthKeyRegenerationRequired):
    """Binding failed for a permanent key known to be older than Telegram's grace period"""

    def __init__(self, dc_id: int, key: bytes) -> None:
        """Retain the rejected key identity to avoid erasing a concurrent replacement

        Args:
            dc_id: Logical Telegram data center identifier.
            key: Permanent key rejected by Telegram, excluded from error text.
        """
        super().__init__("Telegram rejected the permanent authorization key while binding a temporary key")
        self.identity = (dc_id, key)


class _TemporarySender(MTProtoSender):
    """A session that uses its own short-lived key and never persists its salts"""

    def __init__(
        self,
        config: ClientConfig,
        endpoint: ConnectionEndpoint,
        permanent: bytes,
        temporary: AuthKeyExchangeResult,
        attempts: int,
    ) -> None:
        """Create a fresh session with no persistent salt callback and a monotonic renewal deadline

        Args:
            config: Client connection policy, temporary key lifetime and request limits.
            endpoint: Origin or media endpoint where the temporary key was created.
            permanent: Persistent authorization key used only in the binding proof.
            temporary: Fresh temporary key, initial salt and server clock from the exchange.
            attempts: Maximum reconnect attempts on this sender.
        """
        if temporary.expires_at is None:
            raise ProtocolValidationError("missing_temporary_key_expiry")
        duration = temporary.expires_at - (time.time() + temporary.time_offset)
        if duration <= 0 or temporary.auth_key == permanent:
            raise ProtocolValidationError("invalid_temporary_key")
        self.auth_key_dc_id = temporary.dc_id
        self.permanent_key = permanent
        self.renew_at = time.monotonic() + duration - min(60.0, duration / 10)
        super().__init__(
            endpoint,
            config.transport,
            MTProtoState(
                auth_key=temporary.auth_key,
                server_salt=temporary.server_salt,
                session_id=secrets.randbits(64),
                time_offset=temporary.time_offset,
            ),
            reconnect_attempts=attempts,
            max_pending_rpcs=config.max_pending_rpcs,
        )

    @property
    def is_usable(self) -> bool:
        """Reserve time to renew before the server discards this session's key"""
        return super().is_usable and time.monotonic() < self.renew_at


async def _exchange(config: ClientConfig, option: DCOption) -> AuthKeyExchangeResult:
    """Exchange a new temporary key with the selected origin or media endpoint

    Args:
        config: Client connection policy, temporary key lifetime and request limits.
        option: Selected Telegram data center address and endpoint role.
    """
    transport = UnencryptedAuthKeyTransport(ConnectionEndpoint.from_dc(option, test_mode=config.test_mode), config)
    try:
        exchange = AuthKeyExchange(
            transport,
            dc_id=option.id,
            rsa_keys=telegram_rsa_public_keys(test_mode=config.test_mode),
            test_mode=config.test_mode,
            media_only=option.media_only,
        )
        return await exchange.create_auth_key(expires_in=config.temporary_key_lifetime)
    finally:
        await transport.close()


async def _bind_sender(
    config: ClientConfig, option: DCOption, permanent: bytes, created_at: float | None, attempts: int
) -> _TemporarySender:
    """Publish a sender only after binding, without falling back to permanent-key RPCs

    Args:
        config: Client connection policy, temporary key lifetime and request limits.
        option: Selected Telegram data center address and endpoint role.
        permanent: Persistent authorization key used only in the binding proof.
        created_at: Known creation time of the permanent key in local Unix seconds, if available.
        attempts: Maximum reconnect attempts on this sender.
    """
    if option.cdn:
        raise ValueError("CDN authorization is independent of origin key binding")
    endpoint = ConnectionEndpoint.from_dc(option, test_mode=config.test_mode)
    temporary: AuthKeyExchangeResult | None = None
    for attempt in range(2):
        if temporary is None:
            temporary = await _exchange(config, option)
        sender = _TemporarySender(config, endpoint, permanent, temporary, attempts)
        try:
            await sender.bind_temp_auth_key(permanent, temporary, request_timeout=config.request_timeout)
        except BaseException as exc:
            with suppress(Exception):
                await asyncio.shield(sender.disconnect())
            if isinstance(exc, RpcError) and exc.message == "ENCRYPTED_MESSAGE_INVALID":
                if created_at is not None and time.time() - created_at > 60:
                    raise _RejectedPermanentKey(option.id, permanent) from exc
                if attempt == 0:
                    continue
            if isinstance(exc, TransportError) and exc.code == 404 and attempt == 0:
                temporary = None
                continue
            raise
        record_metric("client.temporary_key_bound", 1, attributes={"dc_id": option.id, "media": option.media_only})
        return sender
    raise AssertionError("unreachable temporary key retry")
