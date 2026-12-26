"""High-level Telegram authorization flows and their session persistence."""

from __future__ import annotations

import asyncio
import inspect
import logging
import time
from collections.abc import Awaitable, Callable, Iterable, Mapping
from dataclasses import replace
from typing import Any, Protocol, runtime_checkable

from miniproto.auth.dc import dc_options_from_raw, select_dc_option
from miniproto.auth.login import PhoneLogin
from miniproto.auth.password import compute_check_password
from miniproto.config import ClientConfig
from miniproto.errors import DatacenterMigration, InvalidDatacenter, PasswordRequired, RpcError, classify_rpc_error
from miniproto.observability import emit_event, get_logger, record_metric
from miniproto.raw import functions, types
from miniproto.session.cache import _CachedSessionStorage, _load_without_peers
from miniproto.session.models import DCOption, PeerCacheEntry, SessionRecord, UpdateState, UserIdentity
from miniproto.session.storage import SessionStorage

Callback0 = Callable[[], Awaitable[str] | str]
RawInvoker = Callable[[object], Awaitable[object] | object]
_LOGGER = get_logger("auth")


@runtime_checkable
class SupportsInvoke(Protocol):
    """Object capable of sending a raw Telegram request."""

    async def invoke(self, raw_request: object) -> object:
        """Invoke ``raw_request`` and return its decoded Telegram result.

        Args:
            raw_request: Constructor-backed Telegram request object to send.
        """


class AuthService:
    """Run sign-in and data-center authorization flows for one client session.

    Args:
        config: Client credentials and default data-center configuration.
        storage: Session storage receiving successful authorization state.
        invoker: Callable that sends raw Telegram requests, synchronously or asynchronously.
    """

    def __init__(self, config: ClientConfig, storage: SessionStorage, invoker: RawInvoker) -> None:
        """Bind the client configuration, session storage and raw-request invoker.

        Args:
            config: Client credentials and default data-center configuration.
            storage: Mutable session storage for authorization state.
            invoker: Callable that returns or awaits raw Telegram RPC results.
        """
        self.config = config
        self.storage = storage
        self._invoke = invoker

    async def sign_in_phone(
        self, phone: str, code_callback: Callback0, password_callback: Callback0 | None = None
    ) -> object:
        """Sign in a phone-number account, requesting a code and optional 2FA password.

        Args:
            phone: Account phone number sent to ``auth.sendCode``.
            code_callback: Callable that returns or awaits the verification code.
            password_callback: Callable used only when Telegram requires two-factor authentication.

        Returns:
            The successful Telegram authorization object.

        Raises:
            PasswordRequired: If the account needs 2FA and no password callback was provided.
            SignUpRequired: If the number has no Telegram account.
            RpcError: If Telegram returns an unexpected result for an authorization request.
        """
        started = time.perf_counter()
        try:
            login = await self.begin_phone_login(phone)
            result = await login._with_callbacks(code_callback, password_callback)
        except BaseException as exc:
            _emit_auth_event("auth.sign_in_phone", started, outcome="error", error_type=type(exc).__name__)
            raise
        _emit_auth_event("auth.sign_in_phone", started, outcome="success")
        return result

    async def begin_phone_login(
        self,
        phone: str,
        *,
        active: Callable[[], bool] | None = None,
        on_complete: Callable[[object], Awaitable[None]] | None = None,
    ) -> PhoneLogin:
        """Begin a login with saved future tokens, letting Telegram choose the next challenge.

        Args:
            phone: Phone number with international country code.
            active: Optional guard against a superseded login.
            on_complete: Optional callback receiving the stored Telegram authorization.
        """
        login = PhoneLogin(self, phone, active=active, on_complete=on_complete)
        tokens = _future_auth_tokens((await self._load_record()).metadata)
        request = functions.AuthSendCode(
            phone_number=phone,
            api_id=self.config.api_id,
            api_hash=self.config.api_hash,
            settings=types.CodeSettings(logout_tokens=tuple(tokens) or None),
        )
        await login._accept(await login._send(request))
        return login

    async def sign_in_bot(self, token: str) -> object:
        """Authorize a bot token and persist the authenticated bot identity.

        Args:
            token: Bot authorization token supplied by BotFather.

        Returns:
            The successful Telegram authorization object.

        Raises:
            RpcError: If Telegram does not return an authorization object.
        """
        started = time.perf_counter()
        try:
            authorization = await self._invoke_auth(
                functions.AuthImportBotAuthorization(
                    flags=0, api_id=self.config.api_id, api_hash=self.config.api_hash, bot_auth_token=token
                )
            )
            if not isinstance(authorization, types.AuthAuthorization):
                raise RpcError(
                    "auth.importBotAuthorization returned an unexpected result", request="auth.importBotAuthorization"
                )
            await self._persist_authorization(authorization, phone=None, is_bot=True)
        except BaseException as exc:
            _emit_auth_event("auth.sign_in_bot", started, outcome="error", error_type=type(exc).__name__)
            raise
        _emit_auth_event("auth.sign_in_bot", started, outcome="success")
        return authorization

    async def export_authorization(self, dc_id: int) -> types.AuthExportedAuthorization:
        """Export the current user authorization for import at another data center.

        Args:
            dc_id: Target data-center identifier.

        Returns:
            Telegram's short-lived exported authorization payload.

        Raises:
            RpcError: If Telegram returns an unexpected export response.
        """
        exported = await self._invoke_auth(functions.AuthExportAuthorization(dc_id=dc_id))
        if not isinstance(exported, types.AuthExportedAuthorization):
            raise RpcError("auth.exportAuthorization returned an unexpected result", request="auth.exportAuthorization")
        return exported

    async def import_authorization(self, exported: types.AuthExportedAuthorization) -> object:
        """Import an exported authorization and persist it when it includes user data.

        Args:
            exported: Authorization previously exported for this data center.

        Returns:
            Telegram's import result, which may or may not include an authorization object.
        """
        authorization = await self._invoke_auth(functions.AuthImportAuthorization(id=exported.id, bytes=exported.bytes))
        if isinstance(authorization, types.AuthAuthorization):
            await self._persist_authorization(
                authorization, phone=None, is_bot=bool(getattr(authorization.user, "bot", False))
            )
        return authorization

    async def persist_dc_options(self, raw_config: object) -> tuple[DCOption, ...]:
        """Normalize DC options from ``help.getConfig`` and atomically store them in the session.

        Args:
            raw_config: Telegram configuration result exposing ``dc_options`` and optional ``this_dc``.

        Returns:
            The normalized, persisted data-center options.
        """
        raw_options = getattr(raw_config, "dc_options", ())
        dc_options = dc_options_from_raw(raw_options if isinstance(raw_options, Iterable) else ())
        if not dc_options:
            raise InvalidDatacenter("help.getConfig returned no data center routes")
        if getattr(raw_config, "test_mode", self.config.test_mode) != self.config.test_mode:
            raise InvalidDatacenter("help.getConfig returned routes for the wrong environment")
        expires = getattr(raw_config, "expires", None)
        date = getattr(raw_config, "date", None)

        def persist(payload: Mapping[str, Any] | None) -> SessionRecord:
            """Merge the fetched DC configuration into the latest stored session record.

            Args:
                payload: Latest stored session mapping supplied by ``storage.mutate``.
            """
            current = _session_record_from_payload(payload, self.config.dc_id)
            # this_dc identifies the answering server, only a successful migration can move the account
            select_dc_option(dc_options, current.dc_id or self.config.dc_id, transport=self.config.transport)
            metadata = dict(current.metadata)
            if isinstance(expires, int) and isinstance(date, int):
                metadata["dc_options_expires_at"] = int(time.time()) + max(0, expires - date)
            for name in ("webfile_dc_id", "tmp_sessions", "force_try_ipv6"):
                if hasattr(raw_config, name):
                    metadata[name] = getattr(raw_config, name)
            return replace(current, dc_options=dc_options, metadata=metadata)

        if isinstance(self.storage, _CachedSessionStorage):
            await self.storage._commit_update(persist, preserve_peers=True)
        else:
            await self.storage.mutate(persist)
        return dc_options

    async def select_current_dc(self) -> DCOption:
        """Select an endpoint for the persisted DC, preferring non-media candidates.

        Raises:
            InvalidDatacenter: If the session has no saved DC options.
            ValueError: If the saved options contain no endpoint for the current DC.
        """
        record = await self._load_record()
        dc_id = record.dc_id or self.config.dc_id
        if not record.dc_options:
            raise InvalidDatacenter(f"no DC options stored for dc_id={dc_id}")
        return select_dc_option(
            record.dc_options,
            dc_id,
            prefer_ipv6=bool(record.metadata.get("force_try_ipv6")),
            transport=self.config.transport,
        )

    async def handle_dc_migration(self, error: DatacenterMigration) -> types.AuthExportedAuthorization | None:
        """Prepare Telegram's requested DC migration without changing the active session.

        Authenticated sessions export authorization through the source DC. The caller must prepare the target key, import the authorization when present and atomically activate the target DC, key and salt only after preparation succeeds.

        Args:
            error: Classified Telegram migration response with the target ``dc_id``.

        Returns:
            An exported authorization for authenticated sessions, otherwise ``None``.

        Raises:
            InvalidDatacenter: If Telegram requests the already-selected DC.
        """
        started = time.perf_counter()
        record = await self._load_record()
        if record.dc_id == error.dc_id:
            raise InvalidDatacenter(f"already on migrated dc_id={error.dc_id}")
        if record.user is None:
            _emit_auth_event("auth.dc_migration_prepared", started, outcome="success", target_dc_id=error.dc_id, exported=False)  # fmt: skip
            return None
        exported = await self.export_authorization(error.dc_id)
        _emit_auth_event("auth.dc_migration_prepared", started, outcome="success", target_dc_id=error.dc_id, exported=True)  # fmt: skip
        return exported

    async def _sign_in_password(self, password_callback: Callback0 | None) -> object:
        """Resolve a 2FA callback, construct its SRP proof and submit it to Telegram.

        Args:
            password_callback: Optional callable producing the user's plain-text 2FA password.
        """
        if password_callback is None:
            raise PasswordRequired("account requires a 2FA password callback")
        password = await _resolve_callback(password_callback)
        for attempt in range(2):
            password_state = await self._invoke_auth(functions.AccountGetPassword())
            if not isinstance(password_state, types.AccountPassword):
                raise RpcError("account.getPassword returned an unexpected result", request="account.getPassword")
            check = await asyncio.to_thread(compute_check_password, password, password_state)
            try:
                return await self._invoke_auth(functions.AuthCheckPassword(password=check))
            except RpcError as exc:
                if attempt or exc.message not in {"SRP_ID_INVALID", "SRP_PASSWORD_CHANGED"}:
                    raise
        raise AssertionError("unreachable SRP retry")

    async def _invoke_auth(self, request: object) -> object:
        """Invoke one authorization request and classify Telegram RPC failures.

        Args:
            request: Raw Telegram authorization request to pass to the configured invoker.
        """
        try:
            result = self._invoke(request)
            return await result if inspect.isawaitable(result) else result
        except RpcError as exc:
            classified = classify_rpc_error(exc)
            if classified is exc:
                raise
            raise classified from exc

    async def _persist_authorization(
        self, authorization: types.AuthAuthorization, *, phone: str | None, is_bot: bool
    ) -> None:
        """Persist the authenticated identity, self peer and optional future auth token.

        Args:
            authorization: Successful Telegram authorization result to persist.
            phone: Phone number supplied during user sign-in, if one was supplied.
            is_bot: Whether the authorization flow authenticated a bot token.
        """
        user = _identity_from_authorization(authorization, phone=phone, is_bot=is_bot)
        future_auth_token = getattr(authorization, "future_auth_token", None)

        def persist(payload: Mapping[str, Any] | None) -> SessionRecord:
            """Merge an authorization result with the latest session record.

            Args:
                payload: Latest stored session mapping supplied by ``storage.mutate``.
            """
            record = _session_record_from_payload(payload, self.config.dc_id)
            # Access hashes, foreign credentials and update cursors belong to one login, even for the same user ID
            metadata = _login_metadata(record.metadata)
            if authorization.tmp_sessions is not None:
                metadata["tmp_sessions"] = authorization.tmp_sessions
            if isinstance(future_auth_token, bytes) and future_auth_token:
                tokens = [token for token in _future_auth_tokens(metadata) if token != future_auth_token]
                metadata.pop("future_auth_token", None)
                metadata["future_auth_tokens"] = [*tokens, future_auth_token][-20:]
            return replace(
                record,
                dc_id=record.dc_id or self.config.dc_id,
                user=user,
                peers=_upsert_self_peer((), user),
                update_state=UpdateState(),
                metadata=metadata,
            )

        await self.storage.mutate(persist)

    async def _load_record(self) -> SessionRecord:
        """Load the persisted session as the current structured record."""
        return _session_record_from_payload(await _load_without_peers(self.storage), self.config.dc_id)


def _login_metadata(
    metadata: Mapping[str, Any], *, logged_out: bool = False, future_token: bytes | None = None
) -> dict[str, Any]:
    """Keep routes and future login tokens while detaching credentials from the previous account

    Args:
        metadata: Existing session metadata from the storage transaction.
        logged_out: Remove the salt for the active key and clock information after logout.
        future_token: Optional login token to retain among the twenty newest distinct tokens.
    """
    retained = dict(metadata)
    for name in ("dc_auth", "updates", "update_state_bootstrap_required", "session_import_format", "authorized"):
        retained.pop(name, None)
    if logged_out:
        for name in ("auth_key_created_at", "time_offset", "server_salt", "tmp_sessions"):
            retained.pop(name, None)
    tokens = _future_auth_tokens(metadata)
    if future_token:
        tokens = [token for token in tokens if token != future_token]
        tokens.append(future_token)
    retained.pop("future_auth_token", None)
    if tokens:
        retained["future_auth_tokens"] = tokens[-20:]
    return retained


def _future_auth_tokens(metadata: Mapping[str, Any]) -> list[bytes]:
    """Read the most recent future auth tokens from current or historical session metadata.

    Args:
        metadata: Session metadata loaded before sending a login code.
    """
    values = metadata.get("future_auth_tokens", ())
    tokens = (
        [token for token in values if isinstance(token, bytes) and token] if isinstance(values, list | tuple) else []
    )
    old_token = metadata.get("future_auth_token")
    if isinstance(old_token, bytes) and old_token and old_token not in tokens:
        tokens.append(old_token)
    return tokens[-20:]


def _identity_from_authorization(
    authorization: types.AuthAuthorization, *, phone: str | None, is_bot: bool
) -> UserIdentity:
    """Extract a durable user identity from Telegram's successful authorization result.

    Args:
        authorization: Telegram response supplying the authenticated raw user.
        phone: User-entered phone fallback when Telegram omits it from the raw user.
        is_bot: Bot-flow fallback when Telegram's raw flag is absent.
    """
    user = authorization.user
    return UserIdentity(
        id=int(user.id),
        access_hash=_optional_int(getattr(user, "access_hash", None)),
        is_bot=bool(getattr(user, "bot", False)) or is_bot,
        is_premium=bool(getattr(user, "premium", False)),
        username=_optional_str(getattr(user, "username", None)),
        phone=_optional_str(getattr(user, "phone", None)) or phone,
        first_name=_optional_str(getattr(user, "first_name", None)),
        last_name=_optional_str(getattr(user, "last_name", None)),
    )


def _session_record_from_payload(loaded: Mapping[str, Any] | None, dc_id: int) -> SessionRecord:
    """Load current or legacy session mappings into a structured record.

    Args:
        loaded: Persisted mapping or ``None`` for an empty session.
        dc_id: Default data-center ID used for empty and legacy records.
    """
    from miniproto.invoke import load_session_record

    return load_session_record(loaded, dc_id)


def _upsert_self_peer(peers: tuple[PeerCacheEntry, ...], user: UserIdentity) -> tuple[PeerCacheEntry, ...]:
    """Replace stale self-peer entries with an entry derived from ``user``.

    Args:
        peers: Existing cached peer entries.
        user: Authenticated identity from which to build the self-peer entry.
    """
    entry = PeerCacheEntry(
        id=user.id,
        kind="self",
        access_hash=user.access_hash,
        username=user.username,
        phone=user.phone,
        raw={"is_bot": user.is_bot},
    )
    remaining = tuple(
        peer for peer in peers if not (peer.kind == "self" or (peer.kind == "user" and peer.id == user.id))
    )
    return (entry, *remaining)


async def _resolve_callback(callback: Callback0) -> str:
    """Resolve synchronous or asynchronous credential callbacks to text.

    Args:
        callback: Callable returning or awaiting a credential-like value.
    """
    value = callback()
    resolved = await value if inspect.isawaitable(value) else value
    return str(resolved)


def _optional_int(value: object) -> int | None:
    """Convert a supported scalar to an integer while preserving ``None``.

    Args:
        value: Optional scalar session field to convert.
    """
    if value is None:
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str | bytes | bytearray):
        return int(value)
    return int(str(value))


def _optional_str(value: object) -> str | None:
    """Convert a value to text while preserving ``None``.

    Args:
        value: Optional value to convert using :class:`str`.
    """
    return None if value is None else str(value)


def _emit_auth_event(event: str, started: float, *, outcome: str, **fields: object) -> None:
    """Record a duration metric and structured authorization lifecycle event.

    Args:
        event: Stable authorization event name used for metrics and logs.
        started: Monotonic start timestamp used to derive duration in milliseconds.
        outcome: Event outcome, used to choose log severity and metric attributes.
        **fields: Additional non-secret structured fields emitted with the event.
    """
    duration_ms = (time.perf_counter() - started) * 1000
    record_metric(f"{event}.duration", duration_ms, unit="ms", attributes={"outcome": outcome})
    emit_event(
        _LOGGER,
        logging.ERROR if outcome == "error" else logging.INFO,
        event,
        outcome=outcome,
        duration_ms=duration_ms,
        **fields,
    )
