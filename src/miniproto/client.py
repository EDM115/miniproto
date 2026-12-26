"""High-level asynchronous MTProto client, including lifecycle, messaging, updates and media transfers."""

from __future__ import annotations

import asyncio
import base64
import inspect
import logging
import mimetypes
import os
import random
import tempfile
import time
from collections.abc import AsyncGenerator, Awaitable, Callable, Coroutine, Iterable, Mapping
from contextlib import suppress
from dataclasses import replace
from functools import partial
from pathlib import Path
from typing import Any, Literal, TypeVar, cast, overload

from miniproto.auth.bootstrap import (
    UnencryptedAuthKeyTransport,
    ensure_auth_key,
    rsa_key_from_pem,
    telegram_rsa_public_keys,
)
from miniproto.auth.dc import select_dc_option
from miniproto.auth.key_exchange import AuthKeyExchange
from miniproto.auth.login import PhoneLogin
from miniproto.auth.routes import _DcRoutes
from miniproto.auth.service import AuthService
from miniproto.auth.temporary import _RejectedPermanentKey, _TemporarySender
from miniproto.config import ClientConfig, DeviceInfo
from miniproto.connection.sender import MTProtoSender, QuickAckReceipt, _EnvelopeWorkers
from miniproto.connection.transport import ConnectionEndpoint, TransportError
from miniproto.errors import (
    AmbiguousRpcResult,
    AuthKeyNotFound,
    AuthKeyRegenerationRequired,
    ClientDisconnected,
    DatacenterMigration,
    FloodWait,
    InvalidDatacenter,
    PasswordRequired,
    ProtocolValidationError,
    RpcError,
    TransportFlood,
    Unauthorized,
    classify_rpc_error,
)
from miniproto.file_id import decode_file_id, is_file_id, media_from_file_id
from miniproto.invoke import (
    INIT_CONNECTION_ENVELOPES,
    MethodFloodWaitCache,
    QuickAckRawSender,
    RawSender,
    SenderFactory,
    _innermost_request,
    _sender_fatal_pending,
    _sender_is_usable,
    _unwrap_query,
    build_sender_from_session,
    clear_invalid_auth_key,
    decode_rpc_response,
    is_retryable_request,
    load_session_record,
    mark_sender_initialized,
    method_name_for_request,
    sender_needs_init,
    should_retry_rpc_error,
    should_sleep_for_flood_wait,
    wrap_raw_request,
    wrap_transport_failure,
)
from miniproto.media import (
    DEFAULT_CHUNK_SIZE,
    DEFAULT_DOWNLOAD_CONCURRENCY,
    DEFAULT_DOWNLOAD_PART_SIZE,
    MAX_DOWNLOAD_CHUNK_SIZE,
    Destination,
    DownloadRangeCache,
    FileSource,
    MediaDownloadError,
    MediaDownloadResult,
    download_location_from_media,
    media_from_raw,
    upload_file,
)
from miniproto.media import download_media as download_media_file
from miniproto.media import iter_download_media as iter_download_media_file
from miniproto.media._io import run_io
from miniproto.media.download import _download_location_identity, _is_input_web_file_location
from miniproto.media.lanes import _media_request_weight, _MediaInvokeContext, _MediaRouteChanged, _MediaSenderPool
from miniproto.media.multi_session import (
    download_session_count,
    finish_staged_download,
    open_staged_range,
    plan_download_ranges,
    prepare_staging_directory,
)
from miniproto.media.references import AsyncFileReferenceRefresher, FileReferenceCache, FileReferenceSource
from miniproto.media.scheduler import (
    DEFAULT_DOWNLOAD_LARGE_LIMIT,
    DEFAULT_DOWNLOAD_SMALL_LIMIT,
    MediaSchedulerRegistry,
    MediaTransfer,
)
from miniproto.media.upload import DEFAULT_UPLOAD_CONCURRENCY, _UploadReplay
from miniproto.messages import (
    make_random_id,
    message_from_send_result,
    message_from_update_result,
    messages_from_history_result,
    parse_message_text,
)
from miniproto.mtproto.codec import (
    DEFAULT_GZIP_MAX_OUTPUT_SIZE,
    MAX_GZIP_WRAPPER_DEPTH,
    DestroyAuthKey,
    DestroyAuthKeyResult,
    GzipPacked,
    decode_message_body,
)
from miniproto.observability import emit_event, get_logger, get_metrics_sink, record_metric
from miniproto.peers import PeerCache, input_channel_from_peer, input_peer_from_peer
from miniproto.raw import functions, types
from miniproto.session.cache import _CachedSessionStorage, _complete_storage_operation
from miniproto.session.models import AuthKey, DCOption, SessionRecord
from miniproto.session.storage import EncryptedSQLiteSessionStorage
from miniproto.session.strings import SessionString, SessionStringFormat
from miniproto.session.strings import export_session_string as export_loaded_session_string
from miniproto.session.strings import import_session_string as parse_session_string
from miniproto.tl.codec import TLCodecError, UnknownConstructorError, decode_object
from miniproto.types import Media, Message, NewMessage, Peer, Update, User
from miniproto.updates.manager import UpdateHandler, UpdateManager, filter_logged_out_updates

UpdateT = TypeVar("UpdateT", bound=Update)
_LOGGER = get_logger("client")
_SALT_PERSIST_DELAY = 1.0
_REFERENCE_ERRORS = frozenset(
    {
        "FILE_REFERENCE_EMPTY",
        "FILE_REFERENCE_EXPIRED",
        "FILE_REFERENCE_INVALID",
        "FILE_REFERENCE_%d_EMPTY",
        "FILE_REFERENCE_%d_EXPIRED",
        "FILE_REFERENCE_%d_INVALID",
    }
)


async def _complete_migration_cleanup(operation: Awaitable[None], *, primary_error: BaseException | None) -> None:
    """Finish migration cleanup before propagating its caller's error or cancellation.

    Args:
        operation: Provisional target disconnect or committed migration's source-sender removal.
        primary_error: Failure or cancellation that cleanup must preserve.
    """
    started = time.perf_counter()
    cleanup = asyncio.ensure_future(operation)
    cancellation: asyncio.CancelledError | None = None
    while not cleanup.done():
        try:
            await asyncio.wait((cleanup,))
        except asyncio.CancelledError as exc:
            if cancellation is None:
                cancellation = exc
    try:
        cleanup.result()
    except BaseException as exc:
        _emit_client_event("client.dc_migration_cleanup", started, outcome="error", error_type=type(exc).__name__)
        if primary_error is None and cancellation is None:
            raise
    if primary_error is None and cancellation is not None:
        raise cancellation


async def _cleanup_auxiliary_download_client(auxiliary: Client, *, auxiliary_index: int) -> None:
    """Disconnect a failed auxiliary client, logging cleanup errors while preserving cancellation.

    Args:
        auxiliary: Partially created or failed worker client to disconnect.
        auxiliary_index: Stable worker index included in cleanup telemetry.
    """
    cleanup = asyncio.create_task(auxiliary.disconnect(), name=f"miniproto-auxiliary-cleanup-{auxiliary_index}")
    cancellation: asyncio.CancelledError | None = None
    while not cleanup.done():
        try:
            await asyncio.wait((cleanup,))
        except asyncio.CancelledError as exc:
            if cancellation is None:
                cancellation = exc
    try:
        cleanup.result()
    except BaseException as exc:
        emit_event(
            _LOGGER,
            logging.ERROR,
            "client.download_media.auxiliary_cleanup_failed",
            outcome="error",
            auxiliary_index=auxiliary_index,
            error_type=type(exc).__name__,
        )
    if cancellation is not None:
        raise cancellation


class Client:
    """Async MTProto client for authorization, raw RPCs, messages, updates and media.

    ``connect`` starts local update handling. RPCs create network senders on demand. ``disconnect`` closes the supplied or default session storage, so use a new client and an open storage instance for a later connection.
    """

    def __init__(self, config: ClientConfig, *, _updates_enabled: bool = True) -> None:
        """Initialize an unconnected client and its session, update and media coordinators.

        Args:
            config: Immutable client configuration and session-storage policy.
            _updates_enabled: Internal switch used by auxiliary download clients to avoid starting update handling.

        Raises:
            ValueError: If default SQLite storage is selected and ``MINIPROTO_SESSION_KEY`` is absent or contains fewer than 16 encoded bytes.

        Security:
            If ``config.session_storage`` is omitted, the client prepares encrypted SQLite storage at ``config.session_path``. Protect configuration values, exported session strings and the storage key as credentials.
        """
        self.config = config
        self._session_storage_backend = (
            config.session_storage
            if config.session_storage is not None
            else EncryptedSQLiteSessionStorage(config.session_path)
        )
        self._storage = _CachedSessionStorage(self._session_storage_backend)
        self._updates_enabled = _updates_enabled
        self._bot_token = config.bot_token
        self._connected = False
        self._session_generation = 0
        self._logged_out = False
        self._require_temporary_keys = config.perfect_forward_secrecy
        self._renewal_timer: asyncio.TimerHandle | None = None
        self._maintenance_tasks: set[asyncio.Task[None]] = set()
        self._login_update = asyncio.Event()
        self._login_attempt = 0
        self._managed_auth_requests: set[int] = set()
        self._connect_lock = asyncio.Lock()
        self._migration_lock = asyncio.Lock()
        self._peer_cache = PeerCache(config, self._storage, self.invoke)
        self._routes = _DcRoutes(self)
        self._file_references = FileReferenceCache()
        self._range_cache: DownloadRangeCache | None = None
        self._update_manager = UpdateManager(config, self._storage, self.invoke)
        self._update_manager.on_config_change = self._routes.notify
        self._update_manager.on_business_connection = self._routes.remember_business
        self._update_manager.on_delivery_report = self._report_delivery
        self._update_manager.on_raw_update = self._file_references.observe_update
        self._update_manager._observe_short_sent = self._file_references.observe_short_sent
        self._update_manager._observe_chats = self._file_references.observe_chats
        self._update_manager._prepare_message = self._protect_message
        self._sender: RawSender | None = None
        self._sender_factory: SenderFactory | None = None
        self._sender_lock = asyncio.Lock()
        self._media_pools: dict[tuple[str, int], _MediaSenderPool] = {}
        self._media_pools_lock = asyncio.Lock()
        self._media_workers = _EnvelopeWorkers.for_client(config.media_crypto_workers)
        self._media_schedulers = MediaSchedulerRegistry(
            budget=config.media_budget,
            download_max_bytes=config.media_download_max_in_flight_bytes_per_dc,
            upload_max_bytes=config.media_upload_max_in_flight_bytes_per_dc,
            download_small_limit=config.media_download_small_queue_limit or DEFAULT_DOWNLOAD_SMALL_LIMIT,
            download_large_limit=config.media_download_large_queue_limit or DEFAULT_DOWNLOAD_LARGE_LIMIT,
        )
        # Cache each foreign media DC's auth key and server salt
        self._dc_auth_cache: dict[int, tuple[bytes, int]] = {}
        self._dc_auth_lock = asyncio.Lock()
        self._media_import_locks: dict[int, asyncio.Lock] = {}
        self._authorized_media_keys: dict[int, bytes] = {}
        self._cdn_senders: dict[int, RawSender] = {}
        self._cdn_auth_cache: dict[int, tuple[bytes, int]] = {}
        self._cdn_sender_lock = asyncio.Lock()
        self._receive_dispatch_task: asyncio.Task[None] | None = None
        self._dispatch_sender: RawSender | None = None
        self._latest_server_salt: int | None = None
        self._salt_dirty = False
        self._salt_persist_task: asyncio.Task[None] | None = None
        self._app_config_hash = 0
        self._upload_limit_parts_cache: int | None = None
        self._auxiliary_download_clients: dict[int, Client] = {}
        self._multi_session_download_lock = asyncio.Lock()
        self._method_flood_wait_cache = MethodFloodWaitCache(config.method_flood_cache_size)

    async def __aenter__(self) -> Client:
        """Connect the client and return it for use in an async context manager."""
        await self.connect()
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: object | None
    ) -> None:
        """Disconnect the client when its async context ends, including on an exception.

        Args:
            exc_type: Exception class that left the context or ``None`` on normal exit.
            exc: Exception instance that left the context or ``None`` on normal exit.
            tb: Traceback object supplied by the context-manager protocol or ``None``.
        """
        await self.disconnect()

    @property
    def is_connected(self) -> bool:
        """Return the local lifecycle flag, without checking sender or network connectivity."""
        return self._connected

    async def export_session_string(
        self,
        *,
        format: Literal["miniproto", "telethon", "pyrogram"] = "miniproto",
        passphrase: str | bytes | None = None,
    ) -> SessionString:
        """Export the current stored session as a portable bearer-secret string.

        Args:
            format: Portable session-string dialect, defaulting to miniproto's native format.
            passphrase: Optional protection for native miniproto output. Telethon and Pyrogram output reject passphrases.

        Returns:
            A ``SessionString`` whose ``repr`` is redacted. Printing or converting it to ordinary text still exposes its contents.

        Raises:
            ValueError: If no session payload is stored.
            miniproto.errors.SessionEnvelopeError: If the selected format lacks required state or rejects the supplied options.

        Security:
            The returned value contains bearer credentials, optionally protected by a native-format passphrase. Avoid logging or exposing it.
        """

        payload = await self._storage.load()
        if payload is None:
            raise ValueError("cannot export an empty session")
        record = load_session_record(payload, self.config.dc_id)
        export = partial(
            export_loaded_session_string,
            record,
            format=format,
            passphrase=passphrase,
            api_id=self.config.api_id,
            test_mode=self.config.test_mode,
        )
        return export() if passphrase is None else await asyncio.to_thread(export)

    async def import_session_string(
        self,
        value: str,
        *,
        format: SessionStringFormat = "auto",
        passphrase: str | bytes | None = None,
        replace: bool = False,
        allow_mismatch: bool = False,
    ) -> SessionRecord:
        """Import a portable session into a disconnected client.

        Args:
            value: Serialized session string containing authorization state.
            format: Expected input dialect or ``"auto"`` for detection.
            passphrase: Optional passphrase required to decode a protected string.
            replace: Whether any existing stored payload may be overwritten, defaulting to ``False``.
            allow_mismatch: Whether to bypass Pyrogram API, test-mode and account-kind compatibility checks.

        Returns:
            The imported and stored record, without contacting Telegram to verify its authorization.

        Raises:
            ConnectionError: If the local client lifecycle is connected.
            ValueError: If storage already contains a payload and ``replace`` is false, or Pyrogram compatibility checks fail.
            miniproto.errors.SessionEnvelopeError: If session-string decoding or authentication fails.

        Security:
            ``value`` and ``passphrase`` are sensitive credentials. Import is rejected while connected to avoid replacing active state.
        """

        if self.is_connected:
            raise ConnectionError("session import requires a disconnected client")
        parse = partial(parse_session_string, value, format=format, passphrase=passphrase)
        record = parse() if passphrase is None else await asyncio.to_thread(parse)
        if not allow_mismatch:
            _validate_imported_session_config(record, self.config)

        def store(current: Mapping[str, Any] | None) -> SessionRecord:
            """Reject replacement of any stored payload unless explicitly requested.

            Args:
                current: Existing storage payload supplied atomically by the storage backend.
            """
            if current is not None and not replace:
                raise ValueError("session storage is not empty; pass replace=True to overwrite it")
            return record

        async with self._connect_lock:
            if self.is_connected:
                raise ConnectionError("session import requires a disconnected client")
            store(await self._storage.load())
            await _complete_storage_operation(self._reset_session_runtime(), lambda _result: None)
            await self._storage.mutate(store)
        return record

    async def _reset_session_runtime(self) -> None:
        """Drain old account resources before committing a replacement session"""
        self._session_generation += 1
        self._clear_media_caches()
        self._require_temporary_keys = self.config.perfect_forward_secrecy
        self._logged_out = True
        self._cancel_renewal()
        self._latest_server_salt = None
        self._salt_dirty = False
        salt_task = self._salt_persist_task
        self._salt_persist_task = None
        if salt_task is not None:
            salt_task.cancel()
            with suppress(asyncio.CancelledError):
                await salt_task
        results = await asyncio.gather(
            self._routes.close(),
            self._update_manager._reset_session_state(),
            self._drop_sender(),
            self._close_media_pools(),
            self._close_cdn_senders(),
            self._media_schedulers.close(),
            self._disconnect_auxiliary_download_clients(tuple(self._auxiliary_download_clients.values())),
            return_exceptions=True,
        )
        async with self._dc_auth_lock:
            self._dc_auth_cache.clear()
            self._authorized_media_keys.clear()
            self._media_import_locks.clear()
        async with self._cdn_sender_lock:
            self._cdn_auth_cache.clear()
        self._app_config_hash = 0
        self._upload_limit_parts_cache = None
        self._method_flood_wait_cache = MethodFloodWaitCache(self.config.method_flood_cache_size)
        self._media_schedulers.configure_download_limits(
            small_limit=self.config.media_download_small_queue_limit or DEFAULT_DOWNLOAD_SMALL_LIMIT,
            large_limit=self.config.media_download_large_queue_limit or DEFAULT_DOWNLOAD_LARGE_LIMIT,
        )
        self._bot_token = None
        for result in results:
            if isinstance(result, BaseException):
                raise result

    async def connect(self) -> None:
        """Mark the client connected and start update handling when enabled.

        Repeated calls retain the running update manager. The method serializes with ``disconnect`` and rolls back local connection state if startup fails. Signed-in sessions bootstrap a missing cursor or fetch updates received offline.

        Raises:
            Exception: Propagates storage, sender or update-manager startup failures.
        """
        started = time.perf_counter()
        async with self._connect_lock:
            already_connected = self._connected
            self._connected = True
            try:
                if not already_connected:
                    initial = await self._session_without_peers()
                    self._logged_out = not _has_login(initial)
                    self._require_temporary_keys = (
                        self.config.perfect_forward_secrecy or (initial.metadata.get("tmp_sessions") or 0) > 1
                    )
                    await self._routes.start()
                if self._updates_enabled:
                    await self._update_manager.start()
                    if not already_connected:
                        await self._bootstrap_imported_update_state()
            except BaseException:
                self._connected = False
                self._cancel_renewal()
                await self._routes.close()
                if self._updates_enabled:
                    with suppress(BaseException):
                        await self._update_manager.stop()
                with suppress(BaseException):
                    await self._drop_sender()
                raise
        _emit_client_event(
            "client.connect", started, outcome="success", dc_id=self.config.dc_id, test_mode=self.config.test_mode
        )

    async def disconnect(self) -> None:
        """Stop updates, senders, schedulers, auxiliary clients and session storage.

        Cleanup attempts continue after individual failures, then the first captured error is re-raised. Successful storage closure prevents reusing this client. Update iterators receive no end marker. Cancel a waiting consumer yourself.

        Raises:
            Exception: The first failure encountered while stopping client resources.
        """
        started = time.perf_counter()
        async with self._connect_lock:
            self._connected = False
            self._session_generation += 1
            self._clear_media_caches()
            errors: list[BaseException] = []
            self._login_attempt += 1
            self._login_update.set()
            self._cancel_renewal()
            try:
                await self._routes.close()
            except BaseException as exc:
                errors.append(exc)
            if self._updates_enabled:
                try:
                    await self._update_manager.stop()
                except BaseException as exc:
                    errors.append(exc)
            dispatch_error = await self._stop_receive_dispatch()
            if dispatch_error is not None:
                errors.append(dispatch_error)
            try:
                await self._flush_server_salt()
            except BaseException as exc:
                errors.append(exc)
            sender = self._sender
            take_fatal = getattr(sender, "take_fatal_error", None)
            if callable(take_fatal):
                fatal = take_fatal()
                if fatal is not None:
                    errors.append(fatal)
            try:
                await self._drop_sender()
            except BaseException as exc:
                errors.append(exc)
            try:
                await self._close_media_pools()
            except BaseException as exc:
                errors.append(exc)
            try:
                await self._close_cdn_senders()
            except BaseException as exc:
                errors.append(exc)
            try:
                await self._media_schedulers.close()
            except BaseException as exc:
                errors.append(exc)
            try:
                await self._disconnect_auxiliary_download_clients(tuple(self._auxiliary_download_clients.values()))
            except BaseException as exc:
                errors.append(exc)
            try:
                if self._maintenance_tasks:
                    await asyncio.gather(*tuple(self._maintenance_tasks), return_exceptions=True)
                await self._storage.close()
            except BaseException as exc:
                errors.append(exc)
            if errors:
                _emit_client_event("client.disconnect", started, outcome="error", error_type=type(errors[0]).__name__)
                raise errors[0]
        _emit_client_event("client.disconnect", started, outcome="success")

    async def _session_without_peers(self) -> SessionRecord:
        """Read the login, routing and cursor state without materializing the peer cache"""
        return load_session_record(await self._storage._load_without_peers(), self.config.dc_id)

    async def _bootstrap_imported_update_state(self) -> None:
        """Initialize imported sessions or resume the common update stream for a signed-in account."""
        record = await self._session_without_peers()
        if record.metadata.get("update_state_bootstrap_required") is not True:
            if _has_login(record):
                if record.update_state.pts:
                    self._update_manager._request_difference()
                elif record.user is not None:
                    await self._update_manager.sync_state(include_entities=False)
            return
        await self._update_manager.sync_state(include_entities=False)

        def clear_bootstrap_marker(current: Mapping[str, Any] | None) -> SessionRecord:
            """Remove the persisted one-time update-bootstrap marker.

            Args:
                current: Current session payload from which the imported-state marker is removed.
            """
            current_record = load_session_record(current, self.config.dc_id)
            metadata = dict(current_record.metadata)
            metadata.pop("update_state_bootstrap_required", None)
            return replace(current_record, metadata=metadata)

        await self._storage._commit_update(clear_bootstrap_marker, preserve_peers=True)
        self._logged_out = False

    async def is_authorized(self) -> bool:
        """Return whether the stored key has a known account login.

        This local check requires both the key and an account identity or a validated imported login. Use ``get_me(refresh=True)`` to check Telegram's current view.
        """
        return _has_login(await self._session_without_peers())

    async def log_out(self) -> None:
        """End this Telegram authorization and discard login-scoped state, retaining future authentication tokens.

        This operation invalidates the signed-in session. Use ``disconnect`` to close connections while retaining the login.
        """
        await self.invoke(functions.AuthLogOut(), retry=False)

    def _background(self, operation: Coroutine[Any, Any, None]) -> None:
        """Own background connection work through shutdown and observe any failure

        Args:
            operation: Connection maintenance coroutine owned by the client.
        """
        task = asyncio.create_task(operation)
        self._maintenance_tasks.add(task)

        def finish(completed: asyncio.Task[None]) -> None:
            """Release the completed task and record only the exception class on failure

            Args:
                completed: Finished maintenance operation to remove from the active set.
            """
            self._maintenance_tasks.discard(completed)
            if not completed.cancelled() and (error := completed.exception()) is not None:
                record_metric("client.maintenance_errors", 1, attributes={"error_type": type(error).__name__})

        task.add_done_callback(finish)

    def _cancel_renewal(self) -> None:
        """Disarm the current key renewal when a sender leaves the client"""
        if self._renewal_timer is not None:
            self._renewal_timer.cancel()
            self._renewal_timer = None

    def _schedule_renewal(self, sender: RawSender) -> None:
        """Rebind an active main connection before its temporary key expires

        Args:
            sender: Connection instance associated with this operation.
        """
        self._cancel_renewal()
        if not isinstance(sender, _TemporarySender) or not self._connected:
            return

        async def renew() -> None:
            """Allow in-flight RPCs to settle before refreshing the active session and its update stream"""
            if self._sender is not sender or not self._connected:
                return
            if sender.sender_state.pending_count and time.monotonic() < sender.renew_at + 10:
                self._renewal_timer = asyncio.get_running_loop().call_later(1, begin)
                return
            try:
                await self._ensure_sender()
                if self._updates_enabled and not self._logged_out:
                    self._update_manager._request_difference()
            except (OSError, RpcError):
                if self._connected and self._sender is None:
                    self._update_manager._request_difference()
                raise

        def begin() -> None:
            """Start renewal on the client loop and retain the task through shutdown"""
            self._renewal_timer = None
            self._background(renew())

        self._renewal_timer = asyncio.get_running_loop().call_later(
            max(0.01, sender.renew_at - time.monotonic()), begin
        )

    def _clear_media_caches(self) -> None:
        """Detach this login's caches immediately and drain the implicit cache's producers during shutdown."""
        self._file_references.clear()
        cache, self._range_cache = self._range_cache, None
        if cache is not None:
            self._background(cache.clear())

    def _login_changed(self, *, signed_in: bool) -> None:
        """Detach data from the old login before subsequent calls can use those credentials

        Args:
            signed_in: Whether the transition completed a new login or ended the previous one.
        """
        self._session_generation += 1
        self._clear_media_caches()
        self._logged_out = not signed_in
        self._update_manager._invalidate_login()
        self._routes.reset_business()
        self._peer_cache._invalidate_login()
        self._dc_auth_cache.clear()
        self._authorized_media_keys.clear()
        self._media_import_locks.clear()
        self._cdn_auth_cache.clear()
        self._app_config_hash = 0
        self._upload_limit_parts_cache = None
        self._method_flood_wait_cache = MethodFloodWaitCache(self.config.method_flood_cache_size)
        if not signed_in:
            self._bot_token = None
            self._latest_server_salt = None
            self._salt_dirty = False
            self._cancel_renewal()
        elif isinstance(self._sender, MTProtoSender) and not isinstance(self._sender, _TemporarySender):
            self._sender.on_salt_change = partial(self._on_salt_change, session_generation=self._session_generation)
        pools, self._media_pools = self._media_pools, {}
        cdn, self._cdn_senders = self._cdn_senders, {}
        auxiliaries, self._auxiliary_download_clients = self._auxiliary_download_clients, {}
        if pools or cdn or auxiliaries:
            # An authorization rejection may arrive while the current lane owns its own construction lock
            async def close_old() -> None:
                """Settle detached connections without blocking the lane that reported invalid authorization"""
                await asyncio.gather(
                    *(pool.close() for pool in pools.values()),
                    *(sender.disconnect() for sender in cdn.values()),
                    *(client.disconnect() for client in auxiliaries.values()),
                    return_exceptions=True,
                )

            self._background(close_old())

    def _report_delivery(self, raw_peer: object, ids: tuple[int, ...]) -> None:
        """Report requested Gateway delivery without changing read state or delaying application callbacks

        Args:
            raw_peer: Telegram peer that received the verification messages.
            ids: Message IDs whose delivery Telegram requested for this peer.
        """
        generation = self._session_generation

        async def report() -> None:
            """Resolve the original peer and send the receipt only while the same account is active"""
            if isinstance(raw_peer, types.PeerUser):
                peer = Peer(id=raw_peer.user_id, kind="user")
            elif isinstance(raw_peer, types.PeerChannel):
                peer = Peer(id=raw_peer.channel_id, kind="channel")
            elif isinstance(raw_peer, types.PeerChat):
                peer = Peer(id=raw_peer.chat_id, kind="chat")
            else:
                return
            if generation != self._session_generation or not self._connected:
                return
            target = await self._peer_cache.resolve_input_peer(peer)
            if generation == self._session_generation and self._connected:
                await self.invoke(functions.MessagesReportMessagesDelivery(peer=target, id=ids))

        self._background(report())

    async def _login_completed(self, authorization: object) -> None:
        """Activate a fresh login only after the authorization and identity were persisted

        Args:
            authorization: Successful Telegram authorization paired with the persisted identity.
        """
        self._login_changed(signed_in=True)
        if isinstance(authorization, types.AuthAuthorization) and (authorization.tmp_sessions or 0) > 1:
            self._require_temporary_keys = True
        if self._updates_enabled:
            await self._update_manager.sync_state(include_entities=False)

    async def begin_phone_login(self, phone: str) -> PhoneLogin:
        """Start a step-by-step login for an interactive UI or a command-line prompt.

        Args:
            phone: International phone number including the country code.

        Returns:
            The active ``PhoneLogin``. Inspect its stage before asking for a code. Telegram may authorize a saved future token immediately, request two-step verification, or require email setup.
        """
        await self.connect()
        await self._ensure_authorization_key()
        self._login_attempt += 1
        self._login_update.set()
        attempt = self._login_attempt
        generation = self._session_generation
        service = AuthService(self.config, self._storage, self._invoke_auth_request)
        return await service.begin_phone_login(
            phone,
            active=lambda: (
                self._connected and self._login_attempt == attempt and self._session_generation == generation
            ),
            on_complete=self._login_completed,
        )

    async def sign_in_qr(
        self,
        on_token: Callable[[str, int], Awaitable[None] | None],
        *,
        except_ids: Iterable[int] = (),
        password_callback: Callable[[], Awaitable[str] | str] | None = None,
        timeout: float | None = None,  # noqa: ASYNC109 - covers the entire login across token rotations
    ) -> types.AuthAuthorization:
        """Show rotating login tokens until a signed-in device approves this client.

        Args:
            on_token: Callable receiving a private ``tg://login`` URL and its expiry in Unix seconds. Display it as a QR code locally. Never log the URL or send it to an external QR service.
            except_ids: Account IDs that the authorizing device should exclude.
            password_callback: Optional two-step verification password provider.
            timeout: Optional overall deadline in seconds, including token refresh and approval.

        Returns:
            The stored authorization once Telegram confirms the login.

        Raises:
            TimeoutError: The caller's deadline elapsed.
            PasswordRequired: Two-step verification is required and no provider was supplied.
            RpcError: Telegram rejected the operation or returned an unexpected challenge.
        """
        if not self._updates_enabled:
            raise RuntimeError("QR login requires updates")
        if timeout is not None and (isinstance(timeout, bool) or not 0 < timeout < float("inf")):
            raise ValueError("QR login timeout must be positive")
        async with asyncio.timeout(timeout):
            await self.connect()
            if await self.is_authorized():
                raise RuntimeError("QR login requires a signed-out client")
            await self._ensure_authorization_key()
            self._login_attempt += 1
            self._login_update.set()
            attempt = self._login_attempt
            service = AuthService(self.config, self._storage, self._invoke_auth_request)
            export = functions.AuthExportLoginToken(
                api_id=self.config.api_id, api_hash=self.config.api_hash, except_ids=tuple(except_ids)
            )
            while True:
                self._login_update.clear()
                if attempt != self._login_attempt or not self._connected:
                    raise RuntimeError("QR login was superseded or its client was disconnected")
                try:
                    reply = await self._invoke_auth_request(export)
                    visited: set[int] = set()
                    while isinstance(reply, types.AuthLoginTokenMigrateTo):
                        if reply.dc_id in visited or len(visited) >= 5:
                            raise InvalidDatacenter("QR login migration loop")
                        visited.add(reply.dc_id)
                        async with self._migration_lock:
                            if reply.dc_id != await self._current_dc_id():
                                sender = await self._ensure_sender()
                                await self._migrate_main_session(sender, DatacenterMigration(reply.dc_id, kind="USER"))
                                await self._drop_sender(sender)
                        reply = await self._invoke_auth_request(functions.AuthImportLoginToken(token=reply.token))
                    if isinstance(reply, types.AuthLoginToken):
                        encoded = base64.urlsafe_b64encode(reply.token).rstrip(b"=").decode("ascii")
                        if not encoded:
                            raise RpcError("Telegram returned an empty login token")
                        session = await self._session_without_peers()
                        clock_offset = float(session.metadata.get("time_offset") or 0)
                        if reply.expires > time.time() + clock_offset:
                            displayed = on_token(f"tg://login?token={encoded}", reply.expires)
                            if inspect.isawaitable(displayed):
                                await displayed
                            remaining = reply.expires - time.time() - clock_offset
                            if remaining > 0:
                                with suppress(TimeoutError):
                                    await asyncio.wait_for(self._login_update.wait(), timeout=remaining)
                        else:
                            await asyncio.sleep(0.1)
                        continue
                    if not isinstance(reply, types.AuthLoginTokenSuccess):
                        raise RpcError("auth.exportLoginToken returned an unexpected result")
                    authorization = reply.authorization
                except PasswordRequired:
                    authorization = await service._sign_in_password(password_callback)
                except RpcError as exc:
                    if exc.message == "AUTH_TOKEN_EXPIRED":
                        await asyncio.sleep(0.1)
                        continue
                    raise
                if not isinstance(authorization, types.AuthAuthorization):
                    raise RpcError("QR login did not return an authorization")
                if attempt != self._login_attempt or not self._connected:
                    raise RuntimeError("QR login is no longer active")
                await service._persist_authorization(authorization, phone=None, is_bot=False)
                await self._login_completed(authorization)
                return authorization

    async def sign_in_phone(
        self,
        phone: str,
        code_callback: Callable[[], Awaitable[str] | str],
        password_callback: Callable[[], Awaitable[str] | str] | None = None,
    ) -> object:
        """Authorize a user account with a phone code and optional two-step password callback.

        Args:
            phone: Phone number accepted by Telegram.
            code_callback: Callable returning or awaiting the verification code.
            password_callback: Optional callable returning or awaiting the two-step verification password.

        Returns:
            Telegram's authorization result.

        Security:
            Callbacks are invoked only by the authorization service; avoid logging their returned credentials.
        """
        started = time.perf_counter()
        try:
            login = await self.begin_phone_login(phone)
            result = await login._with_callbacks(code_callback, password_callback)
        except BaseException as exc:
            _emit_client_event(
                "client.sign_in_phone", started, outcome="error", error_type=type(exc).__name__, dc_id=self.config.dc_id
            )
            raise
        _emit_client_event("client.sign_in_phone", started, outcome="success", dc_id=self.config.dc_id)
        return result

    async def sign_in_bot(self, token: str) -> object:
        """Authorize the client as a bot and synchronize updates when enabled.

        Args:
            token: BotFather-issued bearer token.

        Returns:
            Telegram's authorization result.

        Security:
            The token is retained in memory for auxiliary bot download sessions; callers must keep it secret.
        """
        started = time.perf_counter()
        self._login_attempt += 1
        self._login_update.set()
        await self.connect()
        await self._ensure_authorization_key()
        try:
            result = await AuthService(self.config, self._storage, self._invoke_auth_request).sign_in_bot(token)
            self._bot_token = token
            await self._login_completed(result)
        except BaseException as exc:
            _emit_client_event(
                "client.sign_in_bot", started, outcome="error", error_type=type(exc).__name__, dc_id=self.config.dc_id
            )
            raise
        _emit_client_event("client.sign_in_bot", started, outcome="success", dc_id=self.config.dc_id)
        return result

    async def get_me(self, *, refresh: bool = False) -> User:
        """Return the authorized user, optionally bypassing the peer cache.

        Args:
            refresh: Attempt a Telegram fetch before reading cached identity. If the response contains no concrete user, the peer cache can still return its stored identity.

        Raises:
            Unauthorized: If no authorized session is available.
        """
        started = time.perf_counter()
        try:
            user = await self._peer_cache.get_me(refresh=refresh, require_auth_key=True)
            self._logged_out = False
        except BaseException as exc:
            _emit_client_event(
                "client.get_me", started, outcome="error", error_type=type(exc).__name__, refresh=refresh
            )
            raise
        _emit_client_event("client.get_me", started, outcome="success", refresh=refresh, is_bot=user.is_bot)
        return user

    async def resolve_peer(self, peer: Peer | str | int) -> Peer:
        """Resolve a peer object, numeric ID, username, self alias or cached phone number.

        Args:
            peer: Existing peer, signed numeric ID, username or t.me URL, self alias such as ``"me"``, or phone reference beginning with ``+``. Phone lookup requires cached data. For numeric misses, user accounts look up up to 100 dialogs. Bots require an explicit peer kind or a signed chat ID.

        Returns:
            A ``Peer`` identifying the conversation. Numeric and username lookup can return a peer without an access hash. Input-peer conversion rejects users/channels without one.

        Raises:
            Exception: Propagates resolution failures such as missing access data or invalid usernames.
        """
        started = time.perf_counter()
        try:
            resolved = await self._peer_cache.resolve_peer(peer)
        except BaseException as exc:
            _emit_client_event(
                "client.resolve_peer",
                started,
                outcome="error",
                error_type=type(exc).__name__,
                input_type=type(peer).__name__,
            )
            raise
        _emit_client_event(
            "client.resolve_peer", started, outcome="success", input_type=type(peer).__name__, peer_kind=resolved.kind
        )
        return resolved

    async def resolve_peer_photo_location(
        self, peer: Peer | str | int, photo_id: int, *, big: bool = False
    ) -> types.InputPeerPhotoFileLocation:
        """Resolve a profile photo using the strongest permitted peer reference.

        Args:
            peer: The owner of the profile picture.
            photo_id: Telegram's identifier for the picture.
            big: Request the larger variant.

        The returned location can be passed directly to ``download_media``. An access hash from a minimal peer is restricted to this photo lookup.
        """
        return await self._peer_cache.resolve_peer_photo_location(peer, photo_id, big=big)

    async def send_message(
        self,
        peer: Peer | str | int,
        text: str,
        *,
        parse_mode: str | None = None,
        random_id: int | None = None,
        entities: Iterable[object] | None = None,
        request_timeout: float | None = None,
        flood_sleep_threshold: int | None = None,
        retry: bool | None = None,
        quick_ack: bool = False,
        quick_ack_callback: Callable[[QuickAckReceipt], None] | None = None,
        **kwargs: Any,
    ) -> Message:
        """Send text to a resolved peer and return the resulting normalized message.

        Args:
            peer: Peer object, numeric ID or username.
            text: Source text to send.
            parse_mode: Optional text parser; ignored when explicit ``entities`` are supplied.
            random_id: Optional idempotency identifier; a random value is generated by default.
            entities: Optional low-level text entities.
            request_timeout: Optional per-request timeout overriding configuration.
            flood_sleep_threshold: Optional maximum server flood wait to sleep automatically.
            retry: Whether to force or suppress retry eligibility.
            quick_ack: Request a transport quick acknowledgement.
            quick_ack_callback: Optional once-only quick-ack receipt callback.
            **kwargs: Supported Telegram send-message options.

        Returns:
            The sent message normalized from Telegram's update result.

        Raises:
            TypeError: If ``kwargs`` contains unsupported send options.
            ValueError: If ``parse_mode`` is unsupported and explicit ``entities`` were not supplied.
            Exception: Propagates peer resolution and RPC failures.
        """
        started = time.perf_counter()
        options = _send_message_options(kwargs)
        request_id = _message_random_id(random_id)
        resolved_peer = await self._peer_cache.resolve_peer(peer)
        parsed = parse_message_text(text, parse_mode) if entities is None else parse_message_text(text, None)
        request_entities = parsed.entities if entities is None else tuple(entities)
        request = functions.MessagesSendMessage(
            peer=input_peer_from_peer(resolved_peer),
            message=parsed.text,
            random_id=request_id,
            entities=request_entities or None,
            **options,
        )
        try:
            result = await self.invoke(
                request,
                request_timeout=request_timeout,
                flood_sleep_threshold=flood_sleep_threshold,
                retry=retry,
                quick_ack=quick_ack,
                quick_ack_callback=quick_ack_callback,
            )
            if getattr(self.invoke, "__func__", None) is not Client.invoke:
                await self._peer_cache.remember_raw_entities(result)
            message = message_from_send_result(
                result,
                peer=resolved_peer,
                text=parsed.text,
                entities=request_entities,
                random_id=request.random_id,
                schedule_date=request.schedule_date,
                quick_reply_shortcut=request.quick_reply_shortcut,
            )
        except BaseException as exc:
            _emit_client_event(
                "client.send_message",
                started,
                outcome="error",
                error_type=type(exc).__name__,
                peer_kind=resolved_peer.kind,
                text_length=len(parsed.text),
            )
            raise
        _emit_client_event(
            "client.send_message",
            started,
            outcome="success",
            peer_kind=resolved_peer.kind,
            text_length=len(parsed.text),
            message_id=message.id,
        )
        return self._protect_message(message, restricted=request.noforwards)

    def _protect_message(self, message: Message, *, restricted: bool = False) -> Message:
        """Carry known message and conversation restrictions into high-level attachment helpers

        Args:
            message: Normalized Telegram message, including the original source when available.
            restricted: Protection requested by the sender that a short reply may omit.
        """
        media = message.media
        if media is not None and not media.protected and (restricted or self._file_references.is_protected(message)):
            return replace(message, media=replace(media, protected=True))
        return message

    async def get_history(
        self,
        peer: Peer | str | int,
        *,
        limit: int = 100,
        offset_id: int = 0,
        offset_date: int = 0,
        add_offset: int = 0,
        max_id: int = 0,
        min_id: int = 0,
        hash: int = 0,
        request_timeout: float | None = None,
        flood_sleep_threshold: int | None = None,
        retry: bool | None = None,
    ) -> tuple[Message, ...]:
        """Fetch normalized message history for a peer using Telegram pagination fields.

        Args:
            peer: Peer object, numeric ID or username.
            limit: Maximum messages to request, defaulting to 100; zero is allowed.
            offset_id: Message ID pagination offset.
            offset_date: Unix timestamp pagination offset.
            add_offset: Additional relative offset.
            max_id: Upper exclusive message-ID boundary.
            min_id: Lower exclusive message-ID boundary.
            hash: Telegram history hash for not-modified responses.
            request_timeout: Optional per-request timeout overriding configuration.
            flood_sleep_threshold: Optional automatic flood-wait ceiling.
            retry: Whether to force or suppress retry eligibility.

        Returns:
            Concrete messages in Telegram's response order, omitting ``MessageEmpty`` entries. A not-modified response produces an empty tuple.

        Raises:
            ValueError: If ``limit`` is negative.
        """
        started = time.perf_counter()
        if limit < 0:
            raise ValueError("history limit must not be negative")
        resolved_peer = await self._peer_cache.resolve_peer(peer)
        request = functions.MessagesGetHistory(
            peer=input_peer_from_peer(resolved_peer),
            offset_id=int(offset_id),
            offset_date=int(offset_date),
            add_offset=int(add_offset),
            limit=int(limit),
            max_id=int(max_id),
            min_id=int(min_id),
            hash=int(hash),
        )
        try:
            result = await self.invoke(
                request, request_timeout=request_timeout, flood_sleep_threshold=flood_sleep_threshold, retry=retry
            )
            if getattr(self.invoke, "__func__", None) is not Client.invoke:
                await self._peer_cache.remember_raw_entities(result)
            messages = messages_from_history_result(result, fallback_peer=resolved_peer)
        except BaseException as exc:
            _emit_client_event(
                "client.get_history",
                started,
                outcome="error",
                error_type=type(exc).__name__,
                peer_kind=resolved_peer.kind,
                limit=limit,
            )
            raise
        _emit_client_event(
            "client.get_history",
            started,
            outcome="success",
            peer_kind=resolved_peer.kind,
            limit=limit,
            result_count=len(messages),
        )
        if any(message.media is not None for message in messages):
            return tuple(self._protect_message(message) for message in messages)
        return messages

    async def iter_history(
        self,
        peer: Peer | str | int,
        *,
        limit: int | None = None,
        offset_id: int = 0,
        offset_date: int = 0,
        max_id: int = 0,
        min_id: int = 0,
        page_size: int = 100,
        request_timeout: float | None = None,
        flood_sleep_threshold: int | None = None,
        retry: bool | None = None,
    ) -> AsyncGenerator[Message]:
        """Yield concrete messages from newest to oldest, fetching a page only when the caller needs it.

        Args:
            peer: Conversation to read using a user account.
            limit: Maximum messages to yield. Omit for all available history, or pass zero to make no requests.
            offset_id: Start before this message ID. Zero starts at the latest message.
            offset_date: Optional Unix time for the first page.
            max_id: Exclude this ID and newer messages.
            min_id: Exclude this ID and older messages.
            page_size: Maximum messages to fetch at once, from 1 to 100.
            request_timeout: Optional timeout in seconds for each request.
            flood_sleep_threshold: Highest server wait the client may sleep through.
            retry: Optional retry override for each history request.

        Empty messages and service entries advance the pagination cursor without consuming the caller's limit. An overlapping page cannot emit an earlier message twice.
        """
        if limit is not None and (type(limit) is not int or limit < 0):
            raise ValueError("history limit must be a nonnegative integer or None")
        if type(page_size) is not int or not 1 <= page_size <= 100:
            raise ValueError("page_size must be between 1 and 100")
        if any(type(bound) is not int or bound < 0 for bound in (offset_id, offset_date, max_id, min_id)):
            raise ValueError("history offsets and ID bounds must be nonnegative integers")
        cursor = min(offset_id, max_id) if offset_id and max_id else offset_id or max_id
        if limit == 0 or (cursor and cursor <= min_id + 1):
            return
        resolved = await self._peer_cache.resolve_peer(peer)
        input_peer = input_peer_from_peer(resolved)
        emitted = 0
        while limit is None or emitted < limit:
            count = page_size if limit is None else min(page_size, limit - emitted)
            request = functions.MessagesGetHistory(
                peer=input_peer,
                offset_id=cursor,
                offset_date=offset_date,
                add_offset=0,
                limit=count,
                max_id=max_id,
                min_id=min_id,
                hash=0,
            )
            result = await self.invoke(
                request, request_timeout=request_timeout, flood_sleep_threshold=flood_sleep_threshold, retry=retry
            )
            if getattr(self.invoke, "__func__", None) is not Client.invoke:
                await self._peer_cache.remember_raw_entities(result)
            raw_page = _iter_result_messages(result)
            if not raw_page:
                return
            lower = cursor
            for entry in raw_page:
                entry_id = getattr(entry, "id", None)
                if isinstance(entry_id, int) and entry_id > 0 and (not lower or entry_id < lower):
                    lower = entry_id
            for message in messages_from_history_result(result, fallback_peer=resolved):
                if message.id <= min_id or (cursor and message.id >= cursor):
                    continue
                cursor = message.id
                emitted += 1
                yield self._protect_message(message)
                if emitted == limit:
                    return
            if (
                not lower
                or lower <= min_id + 1
                or lower >= request.offset_id > 0
                or isinstance(result, types.MessagesMessages)
            ):
                return
            cursor = lower
            offset_date = 0

    async def edit_message(
        self,
        peer: Peer | str | int,
        message_id: int,
        text: str | None = None,
        *,
        parse_mode: str | None = None,
        entities: Iterable[object] | None = None,
        no_webpage: bool = False,
        invert_media: bool = False,
        media: object | None = None,
        reply_markup: object | None = None,
        schedule_date: int | None = None,
        schedule_repeat_period: int | None = None,
        quick_reply_shortcut_id: int | None = None,
        rich_message: object | None = None,
        request_timeout: float | None = None,
        flood_sleep_threshold: int | None = None,
        retry: bool | None = None,
    ) -> Message:
        """Edit a message's text and optional media settings, returning the updated message.

        Explicit ``entities`` take precedence over ``parse_mode``. Request timeout, flood-wait and retry arguments follow ``invoke`` semantics.

        Args:
            peer: Conversation containing the target message.
            message_id: Telegram message ID to edit within ``peer``.
            text: Replacement text. Omit it for a media, markup or schedule-only edit.
            parse_mode: Optional parser for ``text`` when explicit entities are absent.
            entities: Optional low-level formatting entities that bypass ``parse_mode``.
            no_webpage: Whether Telegram should suppress an automatic webpage preview.
            invert_media: Whether Telegram should place existing media after the text when supported.
            media: Optional replacement raw input-media object.
            reply_markup: Optional replacement raw reply-markup object.
            schedule_date: Optional Unix timestamp for scheduled editing where Telegram permits it.
            schedule_repeat_period: Optional interval in seconds for a recurring scheduled message.
            quick_reply_shortcut_id: Optional quick-reply shortcut context identifier.
            rich_message: Optional raw Telegram rich message document.
            request_timeout: Optional per-request timeout overriding client configuration.
            flood_sleep_threshold: Optional maximum flood-wait seconds to sleep automatically.
            retry: Whether to force or suppress retry eligibility.

        Returns:
            The matching edited message. When Telegram omits it, the fallback keeps the requested message ID, submitted text and current UTC time.
        """
        started = time.perf_counter()
        resolved_peer = await self._peer_cache.resolve_peer(peer)
        parsed = parse_message_text(text or "", parse_mode if entities is None else None)
        request_entities = parsed.entities if entities is None else tuple(entities)
        request = functions.MessagesEditMessage(
            no_webpage=bool(no_webpage),
            invert_media=bool(invert_media),
            peer=input_peer_from_peer(resolved_peer),
            id=int(message_id),
            message=parsed.text if text is not None else None,
            media=media,
            reply_markup=reply_markup,
            entities=request_entities or None,
            schedule_date=schedule_date,
            schedule_repeat_period=schedule_repeat_period,
            quick_reply_shortcut_id=quick_reply_shortcut_id,
            rich_message=rich_message,
        )
        try:
            result = await self.invoke(
                request, request_timeout=request_timeout, flood_sleep_threshold=flood_sleep_threshold, retry=retry
            )
            if getattr(self.invoke, "__func__", None) is not Client.invoke:
                await self._peer_cache.remember_raw_entities(result)
            message = message_from_update_result(
                result,
                fallback_peer=resolved_peer,
                fallback_text=parsed.text,
                entities=request_entities,
                message_id=request.id,
                schedule_date=request.schedule_date,
                quick_reply_shortcut_id=request.quick_reply_shortcut_id,
            )
        except BaseException as exc:
            _emit_client_event(
                "client.edit_message",
                started,
                outcome="error",
                error_type=type(exc).__name__,
                peer_kind=resolved_peer.kind,
                message_id=message_id,
            )
            raise
        _emit_client_event(
            "client.edit_message", started, outcome="success", peer_kind=resolved_peer.kind, message_id=message_id
        )
        return self._protect_message(message)

    async def delete_messages(
        self,
        peer: Peer | str | int,
        message_ids: int | Iterable[int],
        *,
        revoke: bool = True,
        request_timeout: float | None = None,
        flood_sleep_threshold: int | None = None,
        retry: bool | None = None,
    ) -> object:
        """Delete one or more messages and return Telegram's raw affected-history result.

        Channel deletions are scoped to the supplied channel. Private chats and basic groups share an ID sequence. Telegram's regular deletion method receives only the IDs, so the supplied peer cannot protect a message from another chat if the IDs are wrong. Use the separate raw scheduled or quick-reply deletion methods for those message boxes.

        Args:
            peer: Conversation containing the messages.
            message_ids: One message ID or an iterable of message IDs to delete.
            revoke: Whether non-channel deletions should be revoked for other participants, defaulting to ``True``.
            request_timeout: Optional per-request timeout overriding client configuration.
            flood_sleep_threshold: Optional maximum flood-wait seconds to sleep automatically.
            retry: Whether to force or suppress retry eligibility.

        Raises:
            ValueError: If ``message_ids`` is empty.
        """
        started = time.perf_counter()
        ids = _message_id_tuple(message_ids)
        resolved_peer = await self._peer_cache.resolve_peer(peer)
        if resolved_peer.kind == "channel":
            request = functions.ChannelsDeleteMessages(channel=input_channel_from_peer(resolved_peer), id=ids)
        else:
            request = functions.MessagesDeleteMessages(revoke=bool(revoke), id=ids)
        try:
            result = await self.invoke(
                request, request_timeout=request_timeout, flood_sleep_threshold=flood_sleep_threshold, retry=retry
            )
        except BaseException as exc:
            _emit_client_event(
                "client.delete_messages",
                started,
                outcome="error",
                error_type=type(exc).__name__,
                peer_kind=resolved_peer.kind,
                message_count=len(ids),
            )
            raise
        _emit_client_event(
            "client.delete_messages", started, outcome="success", peer_kind=resolved_peer.kind, message_count=len(ids)
        )
        return result

    async def send_file(self, peer: Peer | str | int, file: FileSource, **kwargs: Any) -> Message:
        """Upload or reuse media, send it to ``peer`` and return the resulting message.

        ``file`` accepts local, in-memory or streaming sources and reusable file IDs. Uploads default to ``DEFAULT_CHUNK_SIZE``, ``DEFAULT_UPLOAD_CONCURRENCY`` and two media lanes. Configured media defaults fill omitted ``concurrency`` and ``max_buffer_size`` values. Unknown-size streams may be spooled to disk before upload.

        If Telegram reports a missing file part on the final send, the client can restore that part from the original upload and repeat the same request. Each part is repaired at most once, up to ``max_retries`` repairs per send. This requires an unchanged replayable source and a single uploaded file. Streaming, reusable file IDs, separate thumbnails, video covers and ``retry=False`` disable this recovery.

        Args:
            peer: Destination peer object, numeric ID or username.
            file: Uploadable source or an existing miniproto file ID to reuse without uploading bytes.
            **kwargs: Upload sizing, buffering and progress options, caption/formatting, raw media flags and send controls. ``media_lanes`` defaults to 2, ``0`` uses the main sender. ``upload_limit_parts`` accepts a numeric part cap or ``"app_config"``. The upload ``file_id`` option is a numeric upload identifier.

        Raises:
            TypeError: If unsupported keyword options are provided.
            Exception: Propagates file processing, peer resolution and Telegram RPC failures.
        """
        started = time.perf_counter()
        self._apply_media_config_defaults(kwargs)
        generation = self._session_generation
        upload_flood_threshold_given = "flood_sleep_threshold" in kwargs
        file_options = _send_file_options(kwargs)
        request_id = _message_random_id(file_options["random_id"])
        if file_options["streaming"] and (file_options["as_photo"] or is_file_id(file)):
            raise ValueError("streaming requires a new document upload")
        if file_options["video_cover"] is not None and file_options["ttl_seconds"]:
            raise ValueError("self-destructing videos cannot have a video_cover")
        resolved_peer = await self._peer_cache.resolve_peer(peer)
        file_id_source = file if is_file_id(file) else None
        decoded_file_id = decode_file_id(file_id_source) if file_id_source is not None else None
        try:
            repair = (
                decoded_file_id is None
                and file_options["retry"] is not False
                and file_options["max_retries"] > 0
                and not file_options["streaming"]
                and file_options["thumb"] is None
                and file_options["video_cover"] is None
            )
            async with _UploadReplay() as replay:
                uploaded = None
                if decoded_file_id is None:
                    async with _MediaInvokeContext(
                        self,
                        _media_lane_count(file_options["media_lanes"], file_options["concurrency"]),
                        kind="upload",
                        defer_transfer=True,
                    ) as media_invoke:
                        upload_kwargs: dict[str, Any] = {}
                        if file_options["streaming"]:
                            upload_kwargs["streaming"] = True
                        elif repair:
                            upload_kwargs["_replay"] = replay
                        if upload_flood_threshold_given:
                            upload_kwargs["flood_sleep_threshold"] = file_options["flood_sleep_threshold"]
                        upload_limit_parts = file_options["upload_limit_parts"]
                        if upload_limit_parts == "app_config":
                            upload_kwargs["max_file_parts"] = await self._upload_limit_parts_from_app_config()
                        elif upload_limit_parts is not None:
                            upload_kwargs["max_file_parts"] = int(upload_limit_parts)
                        uploaded = await upload_file(
                            media_invoke,
                            file,
                            file_name=file_options["file_name"],
                            part_size=file_options["part_size"],
                            concurrency=file_options["concurrency"],
                            progress=file_options["progress"],
                            file_id=file_options["file_id"],
                            max_retries=file_options["max_retries"],
                            max_buffer_size=file_options["max_buffer_size"],
                            request_timeout=file_options["request_timeout"],
                            **upload_kwargs,
                        )
                    input_media = _uploaded_input_media(uploaded.input_file, file_options)
                else:
                    input_media = decoded_file_id.to_input_media(
                        spoiler=bool(file_options["spoiler"]),
                        ttl_seconds=file_options["ttl_seconds"],
                        video_cover=file_options["video_cover"],
                        video_timestamp=file_options["video_timestamp"],
                    )
                parsed = (
                    parse_message_text(file_options["caption"], file_options["parse_mode"])
                    if file_options["entities"] is None
                    else parse_message_text(file_options["caption"], None)
                )
                request_entities = (
                    parsed.entities if file_options["entities"] is None else tuple(file_options["entities"])
                )
                request = functions.MessagesSendMedia(
                    peer=input_peer_from_peer(resolved_peer),
                    media=input_media,
                    message=parsed.text,
                    random_id=request_id,
                    entities=request_entities or None,
                    **file_options["send_options"],
                )
                result = await self._send_media_request(request, file_options, replay if repair else None, generation)
            if getattr(self.invoke, "__func__", None) is not Client.invoke:
                await self._peer_cache.remember_raw_entities(result)
            message = message_from_send_result(
                result,
                peer=resolved_peer,
                text=parsed.text,
                entities=request_entities,
                random_id=request.random_id,
                schedule_date=request.schedule_date,
                quick_reply_shortcut=request.quick_reply_shortcut,
            )
        except BaseException as exc:
            _emit_client_event(
                "client.send_file",
                started,
                outcome="error",
                error_type=type(exc).__name__,
                peer_kind=resolved_peer.kind,
            )
            raise
        _emit_client_event(
            "client.send_file",
            started,
            outcome="success",
            peer_kind=resolved_peer.kind,
            size_bytes=uploaded.size
            if uploaded is not None
            else decoded_file_id.size
            if decoded_file_id is not None
            else None,
            parts=uploaded.parts if uploaded is not None else 0,
            big=uploaded.big if uploaded is not None else False,
            reused_file_id=decoded_file_id is not None,
            message_id=message.id,
        )
        return self._protect_message(message, restricted=request.noforwards or bool(file_options["ttl_seconds"]))

    async def _send_media_request(
        self,
        request: functions.MessagesSendMedia,
        options: Mapping[str, Any],
        replay: _UploadReplay | None,
        generation: int,
    ) -> object:
        """Repeat an explicitly rejected send with its original random ID after restoring missing parts or references

        Args:
            request: One final send request, including the original upload reference and deduplication ID.
            options: Normalized upload, retry and acknowledgement settings.
            replay: Source of the exact uploaded part bytes when repair is safe and enabled.
            generation: Login under which the peer was resolved and any upload was started.
        """
        repaired: set[int] = set()
        renewed = False
        callback = options["quick_ack_callback"]

        def acknowledge(receipt: QuickAckReceipt) -> None:
            """Deliver a single receipt across all send attempts

            Args:
                receipt: Quick acknowledgement of a final send attempt.
            """
            nonlocal callback
            if callback is not None:
                notify, callback = callback, None
                notify(receipt)

        while True:
            if generation != self._session_generation:
                raise Unauthorized("login changed while preparing media")
            try:
                return await self.invoke(
                    request,
                    request_timeout=options["request_timeout"],
                    flood_sleep_threshold=options["flood_sleep_threshold"],
                    retry=options["retry"],
                    refresh_file_references=False,
                    quick_ack=options["quick_ack"],
                    quick_ack_callback=acknowledge if callback is not None else None,
                )
            except RpcError as exc:
                if exc.code != 400 or generation != self._session_generation or options["retry"] is False:
                    raise
                error = classify_rpc_error(exc)
                if (
                    not renewed
                    and error.rpc_error_name
                    in {"FILE_REFERENCE_EMPTY", "FILE_REFERENCE_INVALID", "FILE_REFERENCE_EXPIRED"}
                    and options["max_retries"] > 0
                    and not request.allow_paid_stars
                    and not request.allow_paid_floodskip
                ):
                    media = await self._file_references.refresh_media(
                        request.media, self.invoke, self._peer_cache.resolve_peer
                    )
                    if media is request.media:
                        raise
                    request = replace(cast(Any, request), media=media)
                    renewed = True
                    record_metric("media.send.reference_renewed", 1)
                    continue
                if replay is None or len(repaired) >= options["max_retries"]:
                    raise
                index = getattr(error, "value", None)
                if error.rpc_error_name != "FILE_PART_%d_MISSING" or type(index) is not int or index in repaired:
                    raise
                async with _MediaInvokeContext(
                    self,
                    min(1, _media_lane_count(options["media_lanes"], options["concurrency"])),
                    kind="upload",
                    defer_transfer=True,
                ) as invoke:
                    if not await replay.resend(invoke, index):
                        raise
                repaired.add(index)
                record_metric("media.upload.parts_restored", 1)

    async def download_media(
        self, media: object, destination: Destination = None, **kwargs: Any
    ) -> MediaDownloadResult:
        """Download media to memory, a path or a writable destination.

        Downloads default to two media lanes and bounded in-flight bytes. Multi-session mode requires a complete, known-size bot download and sibling session storage. Unsupported cases fall back to one session and emit telemetry.

        Args:
            media: Normalized media, raw media or compatible miniproto file ID to download.
            destination: ``None`` for an in-memory result, a path or a caller-owned writable binary stream.
            **kwargs: Range, resume, buffering, per-part retry and verification options from the media layer, plus ``media_lanes`` (default 2) and ``multi_session`` (default false). ``media_lanes=0`` uses the main sender.

        Returns:
            Download metadata, with ``data`` containing bytes when ``destination`` is omitted.

        Lifecycle:
            Range caches own producers and read-ahead work, which may outlive this call. ``range_cache=True`` selects a cache tied to this login and cleared on disconnect. Explicit cache instances remain caller-owned. Await their ``clear`` method before disconnecting the producer.

        Raises:
            TypeError: If unsupported keyword options are provided.
            Exception: Propagates media-location, destination and RPC failures.
        """
        started = time.perf_counter()
        self._apply_media_config_defaults(kwargs)
        options = _download_media_options(kwargs)
        if self._file_references.is_protected(media):
            if destination is not None:
                raise MediaDownloadError("protected media cannot be saved to a destination")
            options.update(multi_session=False, range_cache=False, range_cache_key=None, read_ahead_bytes=0)
        try:
            use_multi_session = bool(options.pop("multi_session"))
            total_size = _resolve_download_total_size(media, options.get("total_size"))
            if use_multi_session and await self._can_use_multi_session_download(options, total_size):
                assert total_size is not None
                session_count = download_session_count(total_size)
                if session_count > 1:
                    result = await self._download_media_multi_session(
                        media, destination, options, total_size=total_size, session_count=session_count
                    )
                else:
                    result = await self._download_media_single(media, destination, options)
            else:
                result = await self._download_media_single(media, destination, options)
        except BaseException as exc:
            _emit_client_event(
                "client.download_media",
                started,
                outcome="error",
                error_type=type(exc).__name__,
                destination_type=type(destination).__name__,
                concurrency=options["concurrency"],
            )
            raise
        _emit_client_event(
            "client.download_media",
            started,
            outcome="success",
            destination_type=type(destination).__name__,
            bytes_downloaded=result.bytes_downloaded,
            concurrency=options["concurrency"],
        )
        return result

    async def iter_download(self, media: object, **kwargs: Any) -> AsyncGenerator[bytes]:
        """Stream ordered media bytes without materializing the complete download.

        Args:
            media: Normalized media, raw media or compatible miniproto file ID to stream.
            **kwargs: Range, buffering, per-part retry, caching, verification and media-lane options. ``multi_session`` and ``resume`` must remain false. Use ``offset`` for an explicit starting position.

        Yields:
            Ordered downloaded byte chunks as the media layer makes them available.

        Raises:
            ValueError: If ``multi_session`` or ``resume`` is enabled.
            TypeError: If an unsupported keyword option is supplied.

        Lifecycle:
            Await ``aclose`` when stopping early so the iterator cleans up its owned requests. Shared cache producers and read-ahead work retain the cache owner's lifetime.
        """

        self._apply_media_config_defaults(kwargs)
        options = _download_media_options(kwargs)
        if options.pop("multi_session"):
            raise ValueError("multi_session is not supported by iter_download")
        if self._file_references.is_protected(media):
            options.update(range_cache=False, range_cache_key=None, read_ahead_bytes=0)
        if options.pop("resume"):
            raise ValueError("resume is not supported by iter_download; pass an explicit offset instead")
        media_lanes = options.pop("media_lanes")
        total_size = _resolve_download_total_size(media, options.get("total_size"))
        if options.get("file_reference_refresher") is None:
            options["file_reference_refresher"] = self._message_file_reference_refresher(media)
        async with _MediaInvokeContext(
            self,
            _media_lane_count(media_lanes, options["concurrency"]),
            kind="download",
            dc_id=await self._download_dc_id(media, options),
            total_size=total_size,
        ) as media_invoke:
            iterator = iter_download_media_file(media_invoke, media, **options)
            try:
                async for payload in iterator:
                    yield payload
                    del payload
            finally:
                await iterator.aclose()

    async def _download_media_single(
        self, media: object, destination: Destination, options: Mapping[str, Any]
    ) -> MediaDownloadResult:
        """Download through one scheduled media context after installing a reference refresher.

        Args:
            media: Source media used to select a location and optional reference refresher.
            destination: Output target passed through to the media download layer.
            options: Validated download options, including the media-lane count used to create the context.
        """
        download_options = dict(options)
        download_options.pop("media_lanes", None)
        if download_options.get("file_reference_refresher") is None:
            download_options["file_reference_refresher"] = self._message_file_reference_refresher(media)
        async with _MediaInvokeContext(
            self,
            _media_lane_count(options["media_lanes"], options["concurrency"]),
            kind="download",
            dc_id=await self._download_dc_id(media, download_options),
            total_size=_resolve_download_total_size(media, download_options.get("total_size")),
        ) as media_invoke:
            return await download_media_file(media_invoke, media, destination, **download_options)

    async def _download_dc_id(self, media: object, options: dict[str, Any]) -> int | None:
        """Route web locations through Telegram's configured webfile DC and keep bot traffic on origin servers

        Args:
            media: Raw or normalized media source to route to an origin or webfile endpoint.
            options: Mutable download options whose CDN setting may be restricted by account type.
        """
        candidate = media.media if isinstance(media, Message | types.Message) else media
        if isinstance(candidate, Media):
            candidate = candidate.location if candidate.location is not None else candidate.raw
        web = isinstance(candidate, types.WebDocument) or _is_input_web_file_location(candidate)
        if web or options.get("cdn_supported"):
            record = await self._session_without_peers()
            if record.user is not None and record.user.is_bot:
                if web:
                    raise MediaDownloadError("upload.getWebFile is available only to user accounts")
                options["cdn_supported"] = False
            if web:
                dc_id = record.metadata.get("webfile_dc_id")
                if type(dc_id) is not int or dc_id <= 0:
                    await self.refresh_dc_options()
                    record = await self._session_without_peers()
                    dc_id = record.metadata.get("webfile_dc_id")
                if type(dc_id) is not int or dc_id <= 0:
                    raise InvalidDatacenter("help.getConfig did not provide a webfile data center")
                return dc_id
        return _resolve_media_dc_id(media)

    async def _can_use_multi_session_download(self, options: Mapping[str, Any], total_size: int | None) -> bool:
        """Return whether the current bot session can safely use parallel sibling sessions.

        Args:
            options: Validated download options checked for a complete, non-resumed range.
            total_size: Known positive total byte size required to plan worker ranges.
        """
        record = await self._session_without_peers()
        if record.user is None or not record.user.is_bot:
            _emit_multi_session_ignored("account_is_not_bot")
            return False
        if total_size is None or total_size <= 0:
            _emit_multi_session_ignored("unknown_file_size")
            return False
        if int(options["offset"]) != 0 or options["limit"] is not None or bool(options["resume"]):
            _emit_multi_session_ignored("partial_or_resumed_download")
            return False
        return True

    async def _download_media_multi_session(
        self,
        media: object,
        destination: Destination,
        options: Mapping[str, Any],
        *,
        total_size: int,
        session_count: int,
    ) -> MediaDownloadResult:
        """Download disjoint ranges with auxiliary bot sessions and assemble them in order.

        Args:
            media: Source media passed to each assigned worker.
            destination: Final output target used when assembled worker parts are combined.
            options: Validated download configuration copied and narrowed for each worker range.
            total_size: Complete source size used to plan contiguous worker ranges.
            session_count: Preferred number of sessions before availability-based fallback.

        Lifecycle:
            Workers write disjoint ranges to one staging file. Failed or cancelled transfers join their workers before removing it and disconnecting auxiliary clients. Final delivery already running in a thread is joined before cleanup and may finish despite cancellation.
        """
        async with self._multi_session_download_lock:
            original_location = download_location_from_media(media)
            original_identity = _download_location_identity(original_location)
            auxiliaries = await self._ensure_auxiliary_download_clients(session_count)
            available = 1 + len(auxiliaries)
            active_count = 4 if session_count == 4 and available >= 4 else 2 if available >= 2 else 1
            if active_count < session_count:
                _emit_multi_session_ignored(
                    "auxiliary_sessions_unavailable", requested_sessions=session_count, active_sessions=active_count
                )
            active_auxiliaries = auxiliaries[: active_count - 1]
            if active_count == 1:
                return await self._download_media_single(media, destination, options)
            clients = (self, *active_auxiliaries)
            ranges = plan_download_ranges(total_size, session_count=active_count)
            progress = options.get("progress")
            progress_by_worker = [0] * active_count
            progress_lock = asyncio.Lock()
            stopping = False

            async def report(worker_index: int, current: int, _total: int | None) -> None:
                """Aggregate worker progress before forwarding it to the caller callback.

                Args:
                    worker_index: Index of the worker whose current progress changed.
                    current: Bytes downloaded by that worker so far.
                    _total: Per-worker total supplied by the media layer but intentionally replaced by the full transfer total.
                """
                if progress is None or stopping:
                    return
                async with progress_lock:
                    progress_by_worker[worker_index] = current
                    aggregate = sum(progress_by_worker)
                callback_result = progress(aggregate, total_size)
                if inspect.isawaitable(callback_result):
                    await callback_result

            temporary: tempfile.TemporaryDirectory[str] | None = None
            workers: list[asyncio.Task[MediaDownloadResult]] = []
            worker_group: asyncio.Future[list[MediaDownloadResult]] | None = None
            assembly: asyncio.Task[tuple[Destination, bytes | None]] | None = None
            failure: BaseException | None = None
            completed: MediaDownloadResult | None = None
            try:
                parent = Path(destination).parent if isinstance(destination, str | os.PathLike) else None
                temporary = await run_io(
                    prepare_staging_directory, parent, on_cancel=lambda directory: directory.cleanup()
                )
                stage = Path(temporary.name) / "download.part"

                async def download_worker(worker_client: Client, worker_index: int) -> MediaDownloadResult:
                    """Download one assigned range through its own staging file handle.

                    Args:
                        worker_client: Primary or auxiliary client assigned to this range.
                        worker_index: Index selecting the assigned range.
                    """
                    item = ranges[worker_index]
                    worker_options = dict(options)
                    worker_options.update(
                        offset=item.offset,
                        limit=item.limit,
                        total_size=total_size,
                        resume=False,
                        progress=lambda current, total: report(worker_index, current, total),
                        part_size=MAX_DOWNLOAD_CHUNK_SIZE,
                        concurrency=1,
                        media_lanes=1,
                        adaptive_concurrency=True,
                        adaptive_part_size=False,
                        max_part_size=MAX_DOWNLOAD_CHUNK_SIZE,
                        max_in_flight_bytes=None,
                        range_cache=False,
                        read_ahead_bytes=0,
                    )
                    with await run_io(
                        open_staged_range, stage, item.offset, on_cancel=lambda handle: handle.close()
                    ) as output:
                        result = await worker_client._download_media_single(media, output, worker_options)
                        if output.tell() != item.offset + item.limit:
                            raise MediaDownloadError(f"multi-session worker {item.index} wrote an incomplete range")
                        return result

                for index, worker_client in enumerate(clients):
                    workers.append(asyncio.create_task(download_worker(worker_client, index)))
                worker_group = asyncio.gather(*workers)
                # Waiting leaves cancellation and terminal exception retrieval with this owner
                await asyncio.wait((worker_group,))
                results = worker_group.result()
                for item, result in zip(ranges, results, strict=True):
                    if _download_location_identity(result.raw_location) != original_identity:
                        raise MediaDownloadError(f"multi-session worker {item.index} file identity changed")
                    if result.bytes_downloaded != item.limit:
                        raise RuntimeError(
                            f"multi-session worker {item.index} size mismatch: expected {item.limit}, got {result.bytes_downloaded}"
                        )
                assembly = asyncio.create_task(asyncio.to_thread(finish_staged_download, stage, destination, expected_size=total_size))  # fmt: skip
                await asyncio.wait((assembly,))
                resolved_destination, data = assembly.result()
                completed = MediaDownloadResult(
                    bytes_downloaded=total_size,
                    offset=0,
                    destination=resolved_destination,
                    data=data,
                    raw_location=original_location,
                )
            except BaseException as exc:
                failure = exc
            stopping = True

            async def cleanup() -> None:
                """Settle all users of the part files before releasing their files and sessions."""
                nonlocal failure
                for worker in workers:
                    if not worker.done():
                        worker.cancel()
                if workers:
                    await asyncio.gather(*workers, return_exceptions=True)
                if worker_group is not None and not worker_group.cancelled():
                    worker_group.exception()
                if assembly is not None:
                    await asyncio.gather(assembly, return_exceptions=True)
                try:
                    if temporary is not None:
                        await asyncio.to_thread(temporary.cleanup)
                except BaseException as exc:
                    if failure is None:
                        failure = exc
                    emit_event(_LOGGER, logging.ERROR, "client.download_media.temporary_cleanup_failed", outcome="error", error_type=type(exc).__name__)  # fmt: skip
                finally:
                    await self._disconnect_auxiliary_download_clients(auxiliaries)

            cleanup_task = asyncio.create_task(cleanup(), name="miniproto-multi-session-cleanup")
            while not cleanup_task.done():
                try:
                    await asyncio.wait((cleanup_task,))
                except asyncio.CancelledError as exc:
                    if failure is None:
                        failure = exc
                except BaseException:
                    break
            try:
                cleanup_task.result()
            except BaseException as exc:
                if failure is None:
                    failure = exc
            if failure is not None:
                raise failure
            assert completed is not None
            return completed

    async def _ensure_auxiliary_download_clients(self, session_count: int) -> tuple[Client, ...]:
        """Create, authorize and connect compatible sibling bot clients as needed.

        Args:
            session_count: Total desired worker sessions including the primary client.
        """
        primary_record = await self._session_without_peers()
        primary_user = primary_record.user
        if primary_user is None or not primary_user.is_bot:
            return ()
        sibling = getattr(self._session_storage_backend, "sibling", None)
        if not callable(sibling):
            _emit_multi_session_ignored("session_storage_has_no_sibling_support")
            return ()
        clients: list[Client] = []
        for index in range(1, session_count):
            auxiliary = self._auxiliary_download_clients.get(index)
            if auxiliary is None:
                auxiliary_storage = sibling(f"download-{index}")
                auxiliary = Client(
                    replace(self.config, session_storage=auxiliary_storage, bot_token=self._bot_token),
                    _updates_enabled=False,
                )
                auxiliary._sender_factory = self._sender_factory
                cancellation: asyncio.CancelledError | None = None
                cleanup_required = True
                stop_adding_auxiliaries = False
                try:
                    auxiliary_record = await auxiliary._session_without_peers()
                    if auxiliary_record.user is not None and (
                        not auxiliary_record.user.is_bot or auxiliary_record.user.id != primary_user.id
                    ):
                        _emit_multi_session_ignored("auxiliary_session_identity_mismatch", auxiliary_index=index)
                        stop_adding_auxiliaries = True
                    elif auxiliary_record.auth_key is None or auxiliary_record.user is None:
                        if self._bot_token is None:
                            _emit_multi_session_ignored(
                                "bot_token_required_for_auxiliary_session", auxiliary_index=index
                            )
                            stop_adding_auxiliaries = True
                        else:
                            try:
                                await auxiliary.sign_in_bot(self._bot_token)
                            except asyncio.CancelledError:
                                raise
                            except BaseException as exc:
                                _emit_multi_session_ignored(
                                    "auxiliary_session_authorization_failed",
                                    auxiliary_index=index,
                                    error_type=type(exc).__name__,
                                )
                                stop_adding_auxiliaries = True
                            if not stop_adding_auxiliaries:
                                auxiliary_record = await auxiliary._session_without_peers()
                                if (
                                    auxiliary_record.auth_key is None
                                    or auxiliary_record.user is None
                                    or not auxiliary_record.user.is_bot
                                    or auxiliary_record.user.id != primary_user.id
                                ):
                                    _emit_multi_session_ignored(
                                        "auxiliary_session_identity_mismatch", auxiliary_index=index
                                    )
                                    stop_adding_auxiliaries = True
                    if not stop_adding_auxiliaries:
                        if not auxiliary.is_connected:
                            await auxiliary.connect()
                        self._auxiliary_download_clients[index] = auxiliary
                        cleanup_required = False
                except asyncio.CancelledError as exc:
                    cancellation = exc
                except BaseException as exc:
                    if self._auxiliary_download_clients.get(index) is auxiliary:
                        self._auxiliary_download_clients.pop(index)
                    _emit_multi_session_ignored(
                        "auxiliary_session_setup_failed", auxiliary_index=index, error_type=type(exc).__name__
                    )
                    stop_adding_auxiliaries = True
                finally:
                    if cleanup_required:
                        try:
                            await _cleanup_auxiliary_download_client(auxiliary, auxiliary_index=index)
                        except asyncio.CancelledError as exc:
                            if cancellation is None:
                                cancellation = exc
                if cancellation is not None:
                    raise cancellation
                if stop_adding_auxiliaries:
                    break
            if not auxiliary.is_connected:
                await auxiliary.connect()
            clients.append(auxiliary)
        return tuple(clients)

    async def _disconnect_auxiliary_download_clients(self, clients: Iterable[Client]) -> None:
        """Disconnect auxiliary clients concurrently and log, rather than raise, individual failures.

        Args:
            clients: Auxiliary clients to close when they are currently connected.
        """
        selected = tuple(clients)
        for index, cached in tuple(self._auxiliary_download_clients.items()):
            if any(cached is client for client in selected):
                self._auxiliary_download_clients.pop(index, None)
        connected = tuple(client for client in selected if client.is_connected)
        if connected:
            results = await asyncio.gather(*(client.disconnect() for client in connected), return_exceptions=True)
            for client, result in zip(connected, results, strict=True):
                if isinstance(result, BaseException):
                    emit_event(
                        _LOGGER,
                        logging.ERROR,
                        "client.download_media.auxiliary_disconnect_failed",
                        outcome="error",
                        error_type=type(result).__name__,
                        auxiliary_dc_id=client.config.dc_id,
                    )

    async def _upload_limit_parts_from_app_config(self, *, refresh: bool = False) -> int | None:
        """Fetch and cache Telegram's upload part limit while updating scheduler queue limits.

        Args:
            refresh: Ask Telegram to revalidate the cached settings hash.
        """
        if not refresh and self._upload_limit_parts_cache is not None:
            return self._upload_limit_parts_cache
        result = await self.invoke(functions.HelpGetAppConfig(hash=self._app_config_hash))
        if isinstance(result, types.HelpAppConfig):
            self._app_config_hash = result.hash
            record = await self._session_without_peers()
            premium = record.user is not None and record.user.is_premium
            value = _json_object_int(result.config, "upload_max_fileparts_premium") if premium else None
            value = (
                value
                or _json_object_int(result.config, "upload_max_fileparts_default")
                or _json_object_int(result.config, "upload_max_fileparts")
            )
            self._upload_limit_parts_cache = value
            dynamic_small = _json_object_int(result.config, "small_queue_max_active_operations_count")
            dynamic_large = _json_object_int(result.config, "large_queue_max_active_operations_count")
            small_limit = self.config.media_download_small_queue_limit or dynamic_small or DEFAULT_DOWNLOAD_SMALL_LIMIT
            large_limit = self.config.media_download_large_queue_limit or dynamic_large or DEFAULT_DOWNLOAD_LARGE_LIMIT
            self._media_schedulers.configure_download_limits(small_limit=small_limit, large_limit=large_limit)
            return value
        if isinstance(result, types.HelpAppConfigNotModified):
            return self._upload_limit_parts_cache
        return None

    def file_reference_refresher(self, source: FileReferenceSource) -> AsyncFileReferenceRefresher:
        """Create a one-use lookup for a specific file source that the automatic cache omits.

        Pass the callback as ``file_reference_refresher`` to ``download_media`` or ``iter_download`` on this client. Creating the callback makes no request. A rejected reference can trigger a targeted Telegram read, without purchasing media, fetching a URL directly or adding the source to the automatic cache. Discard unused callbacks when the operation ends.

        Args:
            source: An observed WebPage, a message with already revealed paid media, or a request for a single admin-log event or Stars transaction belonging to this login.

        Returns:
            Async callback bound to the client's current login, for a single download.
        """
        return self._file_references.explicit_refresher(source, self.invoke, self._peer_cache.resolve_peer)

    def _message_file_reference_refresher(self, media: object) -> AsyncFileReferenceRefresher | None:
        """Renew a rejected reference from one of the recorded sources for the same file

        Args:
            media: Raw or normalized media, detached location or locally encoded reusable file ID.
        """
        return self._file_references.refresher(media, self.invoke, self._peer_cache.resolve_peer)

    def _apply_media_config_defaults(self, kwargs: dict[str, Any]) -> None:
        """Set omitted media concurrency and buffer options from client configuration.

        Args:
            kwargs: Mutable caller option mapping updated only where these two keys are absent.
        """
        if "concurrency" not in kwargs and self.config.media_concurrency is not None:
            kwargs["concurrency"] = self.config.media_concurrency
        if "max_buffer_size" not in kwargs and self.config.media_max_buffer_size is not None:
            kwargs["max_buffer_size"] = self.config.media_max_buffer_size

    async def get_business_connection(self, connection_id: str) -> types.BotBusinessConnection:
        """Return a bot's current business connection, including rights, disabled state and target DC.

        Connections are cached for this login. The client requests unknown IDs once and applies subsequent changes from Telegram updates. A disabled descriptor can be inspected but cannot be used to send a request.

        Args:
            connection_id: Opaque business connection ID from a bot update.

        Raises:
            ConnectionError: If the client is disconnected or the login changes during lookup.
            RpcError: If Telegram rejects the lookup or omits the requested descriptor.
        """
        return await self._routes.business(connection_id)

    async def invoke(
        self,
        raw_request: object,
        *,
        request_timeout: float | None = None,
        flood_sleep_threshold: int | None = None,
        retry: bool | None = None,
        refresh_file_references: bool = True,
        quick_ack: bool = False,
        quick_ack_callback: Callable[[QuickAckReceipt], None] | None = None,
    ) -> object:
        """Invoke a low-level Telegram request on the appropriate datacenter.

        Default replay permits known read requests and selected writes deduplicated by ``random_id``. ``messages.getBotCallbackAnswer`` is excluded because it triggers a bot callback.

        Args:
            raw_request: Generated TL request object to send.
            request_timeout: Timeout for each sender request attempt, defaulting to ``ClientConfig.request_timeout``. Repeated attempts and flood-wait sleeps can exceed this duration in total.
            flood_sleep_threshold: Maximum flood-wait seconds to sleep. ``None`` inherits configuration, whose default disables sleeping, ``0`` surfaces positive waits.
            retry: ``None`` uses the request's retry-safety classification, ``True`` permits replay, ``False`` suppresses ambiguous transport replay and transient-error retries. Server-rejected flood waits and datacenter migrations can still retry.
            refresh_file_references: On an explicit file-reference rejection, renew the indicated attachment using this login's known sources. Plain calls only, once per rejected position within the request retry limit. Disabled by ``retry=False`` and for calls authorizing paid delivery.
            quick_ack: Request a quick acknowledgement from transports that support it.
            quick_ack_callback: Optional callback invoked at most once with that acknowledgement. Supplying it also requests quick acknowledgement delivery. A receipt confirms transport acceptance, not RPC completion.

        Returns:
            The decoded raw Telegram response.

        Raises:
            ConnectionError: If the client is not connected.
            FloodWait: If a remembered or server flood wait is not slept.
            RpcError: For Telegram RPC failures, including classified variants.
            miniproto.errors.RequestTimeout: If a connected sender's request times out and eligible retries are exhausted.
            miniproto.errors.ClientDisconnected: If a transport failure leaves the client or sender disconnected after retries.
            miniproto.errors.AmbiguousRpcResult: If a transport failure leaves a non-replayable request's execution uncertain.
            miniproto.errors.PendingRpcLimitExceeded: Immediately when this sender already has ``max_pending_rpcs`` requests in flight.
            DatacenterMigration: For a raw file request that requires another DC. The high-level media API follows these redirects.

        Lifecycle:
            Phone, network and user migrations can update the main session and retry even when ``retry=False``. Statistics requests follow a server redirect once on a separate authorized connection. Requests wrapped in ``invokeWithBusinessConnection`` use the connection's advertised DC without moving the bot login. Dedicated media lanes route file migrations. RPC-result decompression uses ``config.transport.max_payload_size`` as its output bound.
        """
        generation = self._session_generation
        pool = None
        business_id = None
        if getattr(type(raw_request), "QUALNAME", "") in INIT_CONNECTION_ENVELOPES:
            _, business_id = _unwrap_query(raw_request)
            if business_id is not None:
                connection = await self.get_business_connection(business_id)
                if connection.disabled:
                    raise classify_rpc_error(RpcError("BUSINESS_CONNECTION_INVALID", code=400))
                if connection.dc_id <= 0:
                    raise InvalidDatacenter("business connection has no target datacenter")
                if connection.dc_id != await self._current_dc_id():
                    pool = await self._get_media_pool(kind="stats", lane_count=1, dc_id=connection.dc_id)
                if generation != self._session_generation:
                    raise ConnectionError("login changed before the business request could be sent")
        if pool is None:
            result = await self._invoke_via_sender(
                raw_request,
                ensure_sender=self._ensure_sender,
                drop_sender=self._drop_sender,
                request_timeout=request_timeout,
                flood_sleep_threshold=flood_sleep_threshold,
                retry=retry,
                quick_ack=quick_ack,
                quick_ack_callback=quick_ack_callback,
                migrate_session=business_id is None,
                refresh_file_references=refresh_file_references,
            )
        else:
            result = await pool.invoke(
                raw_request,
                request_timeout=request_timeout,
                flood_sleep_threshold=flood_sleep_threshold,
                retry=retry,
                quick_ack=quick_ack,
                quick_ack_callback=quick_ack_callback,
            )
        if type(result) is not bool and self._connected and generation == self._session_generation:
            await self._observe_rpc_result(raw_request, result, generation)
        return result

    async def _observe_rpc_result(self, raw_request: object, result: object, generation: int) -> None:
        """Associate returned peers, authorization and sequence counters with the calling login

        Args:
            raw_request: Request whose result is being reconciled with local state.
            result: Decoded Telegram reply or update envelope.
            generation: Login generation captured before the asynchronous operation.
        """
        request = _innermost_request(raw_request)
        result_type = getattr(type(result), "RESULT_TYPE", "")
        if result_type in {"auth.Authorization", "auth.LoginToken", "auth.SentCode"} and isinstance(
            result, types.AuthAuthorization | types.AuthLoginTokenSuccess | types.AuthSentCodeSuccess
        ):
            if id(raw_request) not in self._managed_auth_requests:
                authorization = result if isinstance(result, types.AuthAuthorization) else result.authorization
                if isinstance(authorization, types.AuthAuthorization):
                    await AuthService(self.config, self._storage, self.invoke)._persist_authorization(
                        authorization, phone=None, is_bot=isinstance(request, functions.AuthImportBotAuthorization)
                    )
                    await self._login_completed(authorization)
            return
        if raw_request is request:
            self._file_references.observe(request, result)
        if self._updates_enabled:
            handled = await self._update_manager._feed_rpc_result(request, result, plain_request=raw_request is request)
            if generation != self._session_generation:
                return
            if handled:
                self._peer_cache._mark_observed(request)
                return
        if result_type == "Updates" and isinstance(request, functions.AccountGetBotBusinessConnection):
            self._routes.remember_lookup(request.connection_id, result)
        if self._updates_enabled and result_type in {"Updates", "updates.Difference", "updates.ChannelDifference"}:
            return
        if not self._peer_cache.is_resolving_peer(request):
            await self._peer_cache.remember_raw_entities(result)

    async def _invoke_media_origin(self, request: object, transfer: MediaTransfer, **kwargs: Any) -> object:
        """Charge origin file traffic per wire attempt, including each retry after a flood wait

        Args:
            request: File transfer method for the current home datacenter.
            transfer: Per-DC budget shared by the parts of this transfer.
            **kwargs: Invocation overrides such as request deadlines and retry policy.
        """
        if getattr(self.invoke, "__func__", None) is not Client.invoke:
            async with await transfer.acquire(_media_request_weight(request)):
                return await self.invoke(request, **kwargs)
        return await self._invoke_via_sender(
            request, ensure_sender=self._ensure_sender, drop_sender=self._drop_sender, media_transfer=transfer, **kwargs
        )

    async def _invoke_via_sender(
        self,
        raw_request: object,
        *,
        ensure_sender: Callable[[], Awaitable[RawSender]],
        drop_sender: Callable[[RawSender], Awaitable[None]],
        request_timeout: float | None = None,
        flood_sleep_threshold: int | None = None,
        retry: bool | None = None,
        quick_ack: bool = False,
        quick_ack_callback: Callable[[QuickAckReceipt], None] | None = None,
        without_updates: bool = False,
        migrate_session: bool = True,
        cdn_auth: bool = False,
        media_transfer: MediaTransfer | None = None,
        refresh_file_references: bool = False,
    ) -> object:
        """Run a raw request through a supplied sender lifecycle with retries and telemetry.

        Args:
            raw_request: Generated TL request to wrap, send and decode.
            ensure_sender: Async factory returning a usable sender for this attempt.
            drop_sender: Async callback that detaches a failed sender without dropping a newer replacement.
            request_timeout: Optional request timeout overriding client configuration.
            flood_sleep_threshold: Optional automatic flood-wait sleep ceiling overriding configuration.
            retry: Whether to force or suppress automatic retry eligibility.
            quick_ack: Whether to request transport quick acknowledgement delivery.
            quick_ack_callback: Optional callback for the first quick acknowledgement receipt.
            without_updates: Whether first-request initialization must suppress update delivery.
            migrate_session: Whether a datacenter migration may update the main session rather than be re-raised.
            cdn_auth: Whether this sender belongs exclusively to the runtime CDN credential domain.
            media_transfer: Optional transfer reserving the actual wire weight for each sender attempt.
            refresh_file_references: Whether to repair a plain raw call after a server rejection. Managed file transfers use their own repair policy.
        """
        if not self.is_connected:
            raise ConnectionError("client must be connected before invoking raw requests")
        started = time.perf_counter()
        timeout = self.config.request_timeout if request_timeout is None else request_timeout
        threshold = self.config.flood_sleep_threshold if flood_sleep_threshold is None else flood_sleep_threshold
        retryable = is_retryable_request(raw_request, retry)
        attempts = 0
        migration_attempts = 0
        renewed_positions: set[int | None] | None = None
        slept_so_far = 0.0
        request_name = _request_name(raw_request)
        if quick_ack_callback is not None:
            quick_ack_callback = _first_ack(quick_ack_callback)
        transfer_dc = media_transfer.dc_id if media_transfer is not None else None
        login_generation = self._session_generation

        while True:
            if login_generation != self._session_generation or not self._connected:
                raise ClientDisconnected("login or connection changed before retry", request=raw_request)
            cached_flood_wait = self._method_flood_wait_cache.get(raw_request)
            if cached_flood_wait is not None:
                should_sleep = (
                    should_sleep_for_flood_wait(cached_flood_wait, threshold)
                    and attempts < self.config.max_request_retries
                )
                _record_flood_wait_metric(
                    cached_flood_wait,
                    request=request_name,
                    threshold=threshold,
                    action="sleep" if should_sleep else "raise",
                    source="cache",
                    attempt=attempts + 1,
                    slept_so_far=slept_so_far,
                )
                if should_sleep:
                    attempts += 1
                    try:
                        await asyncio.sleep(cached_flood_wait.seconds)
                    except asyncio.CancelledError:
                        _emit_rpc_event(
                            started, outcome="cancelled", request=request_name, attempts=attempts, retryable=retryable
                        )
                        raise
                    slept_so_far += cached_flood_wait.seconds
                    continue
                _emit_rpc_event(
                    started,
                    outcome="error",
                    request=request_name,
                    attempts=attempts + 1,
                    retryable=retryable,
                    error_type=type(cached_flood_wait).__name__,
                    level=logging.INFO if threshold == 0 else None,
                )
                raise cached_flood_wait
            sender = await ensure_sender()
            sender_auth = _sender_auth_identity(sender)
            if request_name == "auth.logOut" and sender_auth is None and sender is self._sender:
                login = await self._session_without_peers()
                if login.auth_key is not None:
                    sender_auth = (login.auth_key.dc_id, login.auth_key.key)
            wrapped_request = self._prepare_sender_request(
                sender, raw_request, without_updates=without_updates, cdn=cdn_auth
            )
            try:
                permit = await media_transfer.acquire(_media_request_weight(raw_request)) if media_transfer is not None else None  # fmt: skip
                try:
                    if media_transfer is not None and transfer_dc != media_transfer.dc_id:
                        raise _MediaRouteChanged
                    # Connecting or queuing for a permit can outlast the login or another RPC's flood response
                    if not self._connected:
                        raise ClientDisconnected("connection closed before send", request=raw_request)
                    if login_generation != self._session_generation and not (
                        # Rebinding after a permanent-key rejection can still complete anonymous DC discovery
                        self._logged_out
                        and sender is self._sender
                        and isinstance(sender, _TemporarySender)
                        and request_name in {"help.getConfig", "help.getNearestDc"}
                    ):
                        raise ClientDisconnected("login or connection changed before send", request=raw_request)
                    if self._method_flood_wait_cache and self._method_flood_wait_cache.get(raw_request) is not None:
                        continue
                    if quick_ack or quick_ack_callback is not None:
                        raw_result = await cast(QuickAckRawSender, sender).request(
                            wrapped_request,
                            content_related=True,
                            retry_safe=retryable,
                            request_timeout=timeout,
                            quick_ack=True,
                            quick_ack_callback=quick_ack_callback,
                        )
                    else:
                        raw_result = await sender.request(
                            wrapped_request, content_related=True, retry_safe=retryable, request_timeout=timeout
                        )
                    if not isinstance(sender, MTProtoSender) and sender_needs_init(sender):
                        mark_sender_initialized(sender)
                    result = decode_rpc_response(raw_result, raw_request, max_output_size=self.config.transport.max_payload_size)  # fmt: skip
                finally:
                    if permit is not None:
                        permit.release()
                if request_name == "auth.logOut" and isinstance(result, types.AuthLoggedOut):
                    await _complete_storage_operation(
                        self._finish_logout(sender, sender_auth, result.future_auth_token), lambda _result: None
                    )
                elif request_name == "account.deleteAccount" and (result is True or isinstance(result, types.BoolTrue)):
                    await _complete_storage_operation(
                        self._finish_logout(sender, sender_auth, None), lambda _result: None
                    )
                _emit_rpc_event(
                    started, outcome="success", request=request_name, attempts=attempts + 1, retryable=retryable
                )
                return result
            except asyncio.CancelledError:
                _emit_rpc_event(
                    started, outcome="cancelled", request=request_name, attempts=attempts + 1, retryable=retryable
                )
                raise
            except UnknownConstructorError:
                # An older-layer response needs fresh initConnection and update reconciliation
                await drop_sender(sender)
                if self._updates_enabled and migrate_session:
                    self._update_manager._request_difference()
                if retryable and attempts < self.config.max_request_retries:
                    attempts += 1
                    continue
                raise
            except TransportFlood as exc:
                await drop_sender(sender)
                if not retryable:
                    raise AmbiguousRpcResult(request=raw_request) from exc
                if not threshold or attempts >= self.config.max_request_retries:
                    raise
                backoff = min(2 ** min(attempts, 8), max(1.0, self.config.transport.reconnect_backoff_max))
                delay = random.uniform(backoff / 2, backoff)  # noqa: S311 - reconnect jitter carries no secrets
                if delay > threshold:
                    raise
                attempts += 1
                await asyncio.sleep(delay)
                continue
            except FloodWait as exc:
                self._method_flood_wait_cache.remember(raw_request, exc)
                should_sleep = (
                    should_sleep_for_flood_wait(exc, threshold) and attempts < self.config.max_request_retries
                )
                _record_flood_wait_metric(
                    exc,
                    request=request_name,
                    threshold=threshold,
                    action="sleep" if should_sleep else "raise",
                    source="server",
                    attempt=attempts + 1,
                    slept_so_far=slept_so_far,
                )
                if should_sleep:
                    attempts += 1
                    try:
                        await asyncio.sleep(exc.seconds)
                    except asyncio.CancelledError:
                        _emit_rpc_event(
                            started, outcome="cancelled", request=request_name, attempts=attempts, retryable=retryable
                        )
                        raise
                    slept_so_far += exc.seconds
                    continue
                _emit_rpc_event(
                    started,
                    outcome="error",
                    request=request_name,
                    attempts=attempts + 1,
                    retryable=retryable,
                    error_type=type(exc).__name__,
                    # threshold == 0 means the caller (media retry layer)
                    # explicitly handles floods itself: expected control flow,
                    # not an error worth one ERROR line per flood.
                    level=logging.INFO if threshold == 0 else None,
                )
                raise
            except DatacenterMigration as exc:
                if (
                    migrate_session
                    and exc.kind == "STATS"
                    and request_name.startswith("stats.")
                    and exc.dc_id != await self._current_dc_id()
                ):
                    pool = await self._get_media_pool(kind="stats", lane_count=1, dc_id=exc.dc_id)
                    return await pool.invoke(
                        raw_request,
                        request_timeout=timeout,
                        flood_sleep_threshold=threshold,
                        retry=retry,
                        quick_ack=quick_ack,
                        quick_ack_callback=quick_ack_callback,
                    )
                if (
                    not migrate_session
                    or exc.kind not in {"USER", "PHONE", "NETWORK"}
                    or request_name == "auth.exportAuthorization"
                ):
                    # Media-lane requests never migrate the main session; the
                    # caller re-resolves its pool to the indicated DC instead
                    # (FILE_MIGRATE_X handling lives in _MediaInvokeContext).
                    _emit_rpc_event(
                        started,
                        outcome="error",
                        request=request_name,
                        attempts=attempts + 1,
                        retryable=retryable,
                        error_type=type(exc).__name__,
                    )
                    raise
                if self.is_connected and migration_attempts < max(1, self.config.max_request_retries):
                    async with self._migration_lock:
                        if sender is self._sender:
                            await self._migrate_main_session(sender, exc)
                            await drop_sender(sender)
                    migration_attempts += 1
                    attempts += 1
                    continue
                _emit_rpc_event(
                    started,
                    outcome="error",
                    request=request_name,
                    attempts=attempts + 1,
                    retryable=retryable,
                    error_type=type(exc).__name__,
                )
                raise
            except RpcError as exc:
                typed = classify_rpc_error(exc)
                if (
                    refresh_file_references
                    and retry is not False
                    and attempts < self.config.max_request_retries
                    and typed.code == 400
                    and typed.rpc_error_name in _REFERENCE_ERRORS
                    and ("%d" in typed.rpc_error_name) == (type(typed.value) is int)
                    and self._connected
                    and login_generation == self._session_generation
                    and (renewed_positions is None or typed.value not in renewed_positions)
                ):
                    from miniproto.media._reference_requests import renew_request

                    refreshed = await renew_request(
                        raw_request, typed.value, self._file_references, self.invoke, self._peer_cache.resolve_peer
                    )
                    if refreshed is not raw_request:
                        if renewed_positions is None:
                            renewed_positions = set()
                        renewed_positions.add(typed.value)
                        raw_request = refreshed
                        attempts += 1
                        record_metric("rpc.file_reference_renewed", 1, attributes={"request": request_name})
                        continue
                invalid_key = isinstance(typed, AuthKeyNotFound | AuthKeyRegenerationRequired)
                revoked = typed.message in {
                    "SESSION_EXPIRED",
                    "SESSION_REVOKED",
                    "USER_DEACTIVATED",
                    "USER_DEACTIVATED_BAN",
                }
                if invalid_key or revoked:
                    try:
                        if revoked or not isinstance(sender, _TemporarySender):
                            await self._invalidate_sender_auth(sender_auth, cdn=cdn_auth)
                    finally:
                        await drop_sender(sender)
                    if (
                        invalid_key
                        and isinstance(sender, _TemporarySender)
                        and retryable
                        and attempts < self.config.max_request_retries
                    ):
                        attempts += 1
                        continue
                elif not cdn_auth and typed.code == 401 and self._forget_media_authorization(sender_auth):
                    await drop_sender(sender)
                if (
                    typed.message == "MSG_WAIT_TIMEOUT"
                    and isinstance(raw_request, functions.InvokeAfterMsg | functions.InvokeAfterMsgs)
                    and attempts < self.config.max_request_retries
                ):
                    attempts += 1
                    continue
                if retryable and should_retry_rpc_error(typed) and attempts < self.config.max_request_retries:
                    # Server-side 5xx/timeouts are retried on the same connection; dropping
                    # the sender here would fail every other in-flight request on the lane.
                    attempts += 1
                    continue
                _emit_rpc_event(
                    started,
                    outcome="error",
                    request=request_name,
                    attempts=attempts + 1,
                    retryable=retryable,
                    error_type=type(typed).__name__,
                )
                if typed is not exc:
                    raise typed from exc
                raise
            except (TimeoutError, TransportError, ConnectionError) as exc:
                # A per-request failure must not tear down the shared connection. Genuine
                # transport failures are detected by the sender's receive loop, which
                # reconnects internally; dead senders are replaced lazily by ensure_sender.
                if (
                    isinstance(exc, TransportError)
                    and exc.code == 404
                    and (cdn_auth or isinstance(sender, _TemporarySender))
                ):
                    if cdn_auth:
                        await self._invalidate_sender_auth(sender_auth, cdn=True)
                    await drop_sender(sender)
                typed = wrap_transport_failure(exc, raw_request, connected=self.is_connected and sender.is_connected)
                if self.is_connected and retryable and attempts < self.config.max_request_retries:
                    attempts += 1
                    continue
                _emit_rpc_event(
                    started,
                    outcome="error",
                    request=request_name,
                    attempts=attempts + 1,
                    retryable=retryable,
                    error_type=type(typed).__name__,
                )
                raise typed from exc

    async def wait_for_updates(self) -> None:
        """Wait for the current update-processing task to stop or fail

        Call after ``connect`` with updates enabled and before ``disconnect``. A normal disconnect completes the wait. Queue, handler, storage and recovery failures propagate as soon as the task fails. Cancelling this wait leaves update processing running. A later ``connect`` can start a new task after the failure's cause is resolved and requires a new wait, persisted events are not automatically replayed.

        Raises:
            RuntimeError: If no update task has been started or it has already been stopped.
            Exception: The current update task's processing failure.
        """
        await self._update_manager.wait_stopped()

    def iter_updates(self) -> AsyncGenerator[Update]:
        """Yield updates accepted by the update manager's public FIFO queue.

        Multiple iterators compete for items from the same queue. Raw processing persists cursor and duplicate state before delivery. Gap-recovered events may precede the live update that triggered recovery.

        An iterator becomes active on its first ``anext`` and stays active until closed or cancelled. With handlers registered, only active iterators retain new queue entries, callback-only events are not available retroactively. Without handlers, the bounded queue also retains updates before iteration starts.

        Yields:
            Public ``Update`` instances, subject to configured overflow and duplicate suppression.

        Lifecycle:
            ``disconnect`` does not end or wake this iterator. Cancel a waiting consumer or close the iterator when finished.
        """
        return self._update_manager.iter_updates()

    @overload
    def on(self, update_type: type[UpdateT]) -> Callable[[UpdateHandler[UpdateT]], UpdateHandler[UpdateT]]:
        """Return a decorator that registers a handler for ``update_type``.

        Args:
            update_type: Normalized update subclass accepted by the returned decorator.
        """
        ...

    @overload
    def on(self, update_type: type[UpdateT], handler: UpdateHandler[UpdateT]) -> UpdateHandler[UpdateT]:
        """Register and return ``handler`` for ``update_type``.

        Args:
            update_type: Normalized update subclass accepted by ``handler``.
            handler: Synchronous or asynchronous callback to register.
        """
        ...

    def on(
        self, update_type: type[UpdateT], handler: UpdateHandler[UpdateT] | None = None
    ) -> UpdateHandler[UpdateT] | Callable[[UpdateHandler[UpdateT]], UpdateHandler[UpdateT]]:
        """Register an update handler directly or return a decorator for that handler type.

        Handlers match with ``isinstance`` and run sequentially. Callback-only delivery retains no iterator copies. With an active iterator, public-queue admission precedes handlers and ``drop_newest`` overflow skips their delivery. Background handler failures are logged. With explicit ``"raise"`` policy they stop processing and propagate through ``wait_for_updates``, subsequent raw intake and disconnect.

        Args:
            update_type: Normalized update subclass accepted by the handler.
            handler: Optional handler. When omitted, the returned callable decorates one.

        Returns:
            The registered handler or a decorator that registers it.
        """
        if handler is None:
            return self._update_manager.on(update_type)
        return self._update_manager.on(update_type, handler)

    async def _emit_update(self, update: Update) -> None:
        """Deliver an already-normalized update through the update manager.

        Args:
            update: Normalized update to queue and dispatch.
        """
        await self._update_manager.emit_update(update)

    async def _emit_new_message(self, update: NewMessage) -> None:
        """Deliver a normalized new-message update through the generic update path.

        Args:
            update: New-message update to pass to the generic update manager.
        """
        await self._emit_update(update)

    async def _handle_raw_update(self, raw_update: object) -> None:
        """Normalize and handle a raw Telegram update through the update manager.

        Args:
            raw_update: Low-level Telegram update or update container to process synchronously.
        """
        await self._update_manager.handle_raw_update(raw_update)

    async def _feed_raw_update(self, raw_update: object) -> None:
        """Queue a raw Telegram update for manager processing.

        Args:
            raw_update: Low-level Telegram update or update container to enqueue.
        """
        await self._update_manager.feed_raw_update(raw_update)

    def _origin_config(self) -> ClientConfig:
        """Retain the server's PFS requirement through key replacement and an in-progress migration"""
        if self._require_temporary_keys and not self.config.perfect_forward_secrecy:
            return replace(self.config, perfect_forward_secrecy=True)
        return self.config

    def _origin_sender_usable(self, sender: RawSender) -> bool:
        """Check connection health and honor a newly advertised temporary-key requirement

        Args:
            sender: Connection instance associated with this operation.
        """
        return _sender_is_usable(sender) and (
            not self._require_temporary_keys
            or not isinstance(sender, MTProtoSender)
            or isinstance(sender, _TemporarySender)
        )

    async def _ensure_sender(self) -> RawSender:
        """Return the usable main sender, lazily rebuilding it after fatal disconnection."""
        session_generation = self._session_generation
        sender = self._sender
        if sender is not None and self._origin_sender_usable(sender) and not _sender_fatal_pending(sender):
            return sender
        async with self._sender_lock:
            sender = self._sender
            fatal: BaseException | None = None
            if sender is not None:
                take_fatal = getattr(sender, "take_fatal_error", None)
                if callable(take_fatal):
                    fatal = take_fatal()
                if fatal is None and self._origin_sender_usable(sender):
                    # A momentarily-disconnected sender self-heals on the next
                    # request; rebuilding it here would churn sessions every time
                    # Telegram sheds a connection.
                    return sender
                self._sender = None
                await self._stop_receive_dispatch(for_sender=sender)
                await sender.disconnect()
                record_metric("client.sender_drops", 1, attributes={"reason": "disconnected"})
                if fatal is not None:
                    # Surface fatal receive-loop failures on the next call instead of
                    # silently rebuilding; the follow-up call reconnects cleanly.
                    raise fatal
            if self._sender is None:
                try:
                    self._sender = await build_sender_from_session(
                        self._origin_config(),
                        self._storage,
                        self._sender_factory,
                        server_salt_override=self._latest_server_salt,
                        on_salt_change=lambda salt: self._on_salt_change(salt, session_generation=session_generation),
                    )
                except _RejectedPermanentKey as exc:
                    await self._invalidate_sender_auth(exc.identity, cdn=False)
                    await ensure_auth_key(self.config, self._storage)
                    self._sender = await build_sender_from_session(
                        self._origin_config(), self._storage, self._sender_factory
                    )
                self._schedule_renewal(self._sender)
                record_metric("client.sender_builds", 1)
                if self._updates_enabled:
                    self._start_receive_dispatch(self._sender)
            return self._sender

    def _forget_media_authorization(self, identity: tuple[int, bytes] | None) -> bool:
        """Forget a rejected foreign authorization without touching a newer key for the same DC

        Args:
            identity: Data center and key captured before dispatch, or None if provenance is unknown.
        """
        if identity is None or self._authorized_media_keys.get(identity[0]) != identity[1]:
            return False
        del self._authorized_media_keys[identity[0]]
        return True

    async def _finish_logout(self, sender: RawSender, identity: tuple[int, bytes] | None, token: bytes | None) -> None:
        """Commit confirmed logout before best-effort cleanup of the revoked connection

        Args:
            sender: Connection instance associated with this operation.
            identity: Data center and key captured before dispatch, or None if provenance is unknown.
            token: Optional future authentication token returned by Telegram.
        """
        try:
            await self._invalidate_sender_auth(identity, cdn=False, future_token=token)
            if isinstance(sender, MTProtoSender) and not isinstance(sender, _TemporarySender):
                try:
                    response = await sender._request_service(
                        DestroyAuthKey(), request_timeout=self.config.request_timeout
                    )
                    if not isinstance(response, DestroyAuthKeyResult) or response.status == "fail":
                        record_metric("client.auth_key_destroy_failed", 1)
                except (OSError, RpcError, ValueError):
                    record_metric("client.auth_key_destroy_failed", 1)
        finally:
            await self._drop_sender(sender)

    async def _invalidate_sender_auth(
        self, identity: tuple[int, bytes] | None, *, cdn: bool, future_token: bytes | None = None
    ) -> None:
        """Invalidate only the rejected sender's snapshotted key in its credential domain.

        Args:
            identity: Sender DC and encryption key captured before dispatch, or absent for unknown provenance.
            cdn: Whether credentials belong exclusively to the runtime CDN cache.
            future_token: Optional future authentication token from a successful logout.
        """
        if identity is None:
            return
        dc_id, key = identity
        if cdn:
            async with self._cdn_sender_lock:
                cached = self._cdn_auth_cache.get(dc_id)
                if cached is not None and cached[0] == key:
                    self._cdn_auth_cache.pop(dc_id)
            return
        async with self._dc_auth_lock:
            self._forget_media_authorization(identity)
            cached = self._dc_auth_cache.get(dc_id)
            if cached is not None and cached[0] == key:
                self._dc_auth_cache.pop(dc_id)
            cleared = await clear_invalid_auth_key(
                self._storage,
                self.config,
                expected_auth_key=AuthKey(dc_id=dc_id, key=key),
                forget_login=True,
                future_token=future_token,
            )
            if cleared:
                self._login_changed(signed_in=False)

    async def _ensure_authorization_key(self) -> None:
        """Ensure the current session has an MTProto authorization key."""
        await ensure_auth_key(self.config, self._storage)
        if self.is_connected:
            await self._routes.start()

    async def refresh_dc_options(self) -> tuple[DCOption, ...]:
        """Fetch current Telegram data center routes and atomically persist them without changing accounts.

        Simultaneous callers share a request. Explicit refresh also works when automatic discovery is disabled.

        Raises:
            ConnectionError: The client is disconnected.
            InvalidDatacenter: Telegram returned a missing or incompatible configuration.
            ValueError: The response has no usable endpoint for the active DC.
        """
        return await self._routes.refresh()

    async def _invoke_auth_request(self, raw_request: object) -> object:
        """Invoke an authentication request without ambiguous transport replay.

        Args:
            raw_request: Authentication-related generated TL request to send through the main client.
        """
        self._managed_auth_requests.add(id(raw_request))
        try:
            return await self.invoke(raw_request, retry=False)
        finally:
            self._managed_auth_requests.discard(id(raw_request))

    async def _migrate_main_session(self, sender: RawSender, error: DatacenterMigration) -> None:
        """Create and authorize a target-DC key before activating a migrated session.

        Cancellation before activation retains the source session. Once activation starts, its atomic storage mutation completes, reconciles the active salt and removes the source sender before cancellation propagates.

        Args:
            sender: Current source-DC sender whose authorization remains usable for export.
            error: Telegram migration response identifying the target datacenter.
        """
        started = time.perf_counter()
        before = await self._session_without_peers()
        exported = await AuthService(self.config, self._storage, self.invoke).handle_dc_migration(error)
        target_key, target_salt = await self._ensure_media_dc_auth(error.dc_id, allow_media_only=False)
        target_sender = await build_sender_from_session(
            self._origin_config(),
            self._storage,
            self._sender_factory,
            fresh_session_id=True,
            server_salt_override=target_salt,
            dc_id_override=error.dc_id,
            auth_key_override=target_key,
            allow_media_only=False,
        )
        primary_error: BaseException | None = None
        try:
            if exported is not None:
                await self._import_exported_authorization(target_sender, exported, error.dc_id)
        except BaseException as exc:
            primary_error = exc
            raise
        finally:
            await _complete_migration_cleanup(target_sender.disconnect(), primary_error=primary_error)

        def activate(payload: Mapping[str, Any] | None) -> SessionRecord:
            """Activate the target key while retaining the source key by DC.

            Args:
                payload: Latest session payload after target-key persistence.
            """
            current = load_session_record(payload, self.config.dc_id)
            metadata = dict(current.metadata)
            dc_auth = dict(cast(Mapping[str, Any], metadata.get("dc_auth") or {}))
            if before.auth_key is not None:
                source_salt = int(before.metadata.get("server_salt", self._latest_server_salt) or 0)
                dc_auth[str(before.dc_id)] = {"key": before.auth_key.key, "salt": source_salt}
            metadata["dc_auth"] = dc_auth
            metadata["server_salt"] = target_salt
            return replace(
                current, dc_id=error.dc_id, auth_key=AuthKey(dc_id=error.dc_id, key=target_key), metadata=metadata
            )

        target_activated = False

        def reconcile_target(_committed: bool | None) -> None:
            """Record successful activation before any deferred cancellation propagates.

            Args:
                _committed: Successful storage result whose completion establishes target activation.
            """
            nonlocal target_activated
            self._latest_server_salt = target_salt
            target_activated = True

        try:
            await _complete_storage_operation(
                self._storage._commit_update(activate, preserve_peers=True), reconcile_target
            )
        except asyncio.CancelledError as exc:
            if target_activated:
                await _complete_migration_cleanup(self._drop_sender(sender), primary_error=exc)
            raise
        _emit_client_event("client.dc_migration", started, outcome="success", target_dc_id=error.dc_id)

    async def _drop_sender(self, expected: RawSender | None = None) -> None:
        """Disconnect the main sender unless ``expected`` has already been replaced.

        Args:
            expected: Optional sender that must still be current before it is disconnected.
        """
        async with self._sender_lock:
            sender = self._sender
            if expected is not None and sender is not expected:
                # A stale caller must never disconnect a sender that was already
                # replaced; the replacement may be serving other in-flight requests.
                record_metric("client.sender_drop_skipped", 1)
                return
            self._sender = None
            self._cancel_renewal()
        if sender is not None:
            await self._stop_receive_dispatch(for_sender=sender)
            await sender.disconnect()
            record_metric("client.sender_drops", 1)

    def _start_receive_dispatch(self, sender: RawSender) -> None:
        """Start pushed-update dispatch when ``sender`` exposes a receive-message method.

        Args:
            sender: Main sender whose pushed message stream should be decoded for updates.
        """
        recv_message = getattr(sender, "recv_message", None)
        if not callable(recv_message):
            return
        if isinstance(sender, MTProtoSender):
            sender.on_new_session = self._update_manager._request_difference
            sender.on_incoming_dropped = self._update_manager._request_difference
        self._dispatch_sender = sender
        self._receive_dispatch_task = asyncio.create_task(self._receive_dispatch_loop(sender))

    async def _stop_receive_dispatch(self, *, for_sender: RawSender | None = None) -> BaseException | None:
        """Cancel and await receive dispatch, returning a non-cancellation task failure.

        Args:
            for_sender: Optional sender identity that must own the current dispatch task before it is stopped.
        """
        task = self._receive_dispatch_task
        if task is None:
            return None
        if for_sender is not None and self._dispatch_sender is not for_sender:
            return None
        self._receive_dispatch_task = None
        self._dispatch_sender = None
        if not task.done():
            task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            return None
        except BaseException as exc:
            record_metric("client.receive_dispatch_errors", 1, attributes={"error_type": type(exc).__name__})
            return exc
        return None

    async def _receive_dispatch_loop(self, sender: RawSender) -> None:
        """Decode pushed payloads from ``sender`` and feed valid updates to the manager.

        Args:
            sender: Sender exposing the receive-message method checked by the caller.
        """
        recv_message = getattr(sender, "recv_message")  # noqa: B009 - checked by caller
        while True:
            message = await recv_message()
            try:
                raw_update = _decode_pushed_payload(message.body, max_output_size=self.config.transport.max_payload_size)  # fmt: skip
            except UnknownConstructorError:
                record_metric("client.unknown_update_constructor", 1)
                self._background(self._recover_layer(sender))
                return
            except (TLCodecError, ValueError) as exc:
                record_metric("client.update_decode_errors", 1, attributes={"error_type": type(exc).__name__})
                self._update_manager._request_difference()
                continue
            finally:
                del message
            if raw_update is None:
                continue
            if self._logged_out:
                raw_update = filter_logged_out_updates(raw_update)
                if raw_update is None:
                    continue
                if any(isinstance(unit.raw, types.UpdateLoginToken) for unit in getattr(raw_update, "units", ())):
                    self._login_update.set()
            record_metric("client.raw_updates_dispatched", 1)
            try:
                await self._update_manager.feed_raw_update(raw_update)
            except asyncio.QueueFull:
                record_metric("client.receive_dispatch_errors", 1, attributes={"error_type": "QueueFull"})
                self._update_manager._request_difference()
            finally:
                del raw_update

    async def _recover_layer(self, sender: RawSender) -> None:
        """Replace an outdated application layer after the old dispatch task has returned

        Args:
            sender: Connection instance associated with this operation.
        """
        if sender is not self._sender or not self._connected:
            return
        await self._drop_sender(sender)
        if self._connected and not self._logged_out:
            self._update_manager._request_difference()

    def _on_salt_change(self, server_salt: int, *, session_generation: int | None = None) -> None:
        """Record a changed main-session salt and schedule debounced persistence.

        Args:
            server_salt: Newly observed main-session MTProto server salt.
            session_generation: Sender's account generation, when called by a sender callback
        """
        if session_generation is not None and session_generation != self._session_generation:
            return
        self._latest_server_salt = server_salt
        self._salt_dirty = True
        if self._salt_persist_task is None or self._salt_persist_task.done():
            self._salt_persist_task = asyncio.create_task(self._persist_server_salt_later())

    async def _persist_server_salt_later(self) -> None:
        """Persist a changed server salt after the debounce interval, recording failures."""
        # Debounced so a burst of salt changes mid-transfer does not fsync per change.
        try:
            while self._salt_dirty:
                await asyncio.sleep(_SALT_PERSIST_DELAY)
                await self._persist_server_salt()
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            record_metric("client.salt_persist_errors", 1, attributes={"error_type": type(exc).__name__})

    async def _flush_server_salt(self) -> None:
        """Cancel pending salt debounce work and persist the latest salt immediately."""
        task = self._salt_persist_task
        self._salt_persist_task = None
        if task is not None and not task.done():
            task.cancel()
            with suppress(asyncio.CancelledError):
                await task
        await self._persist_server_salt()

    async def _persist_server_salt(self) -> None:
        """Store a dirty current server salt in session metadata."""
        salt = self._latest_server_salt
        if salt is None or not self._salt_dirty:
            return

        def persist(payload: Mapping[str, Any] | None) -> SessionRecord:
            """Replace session metadata with the latest persisted server salt.

            Args:
                payload: Current session payload from which metadata is copied and updated.
            """
            record = load_session_record(payload, self.config.dc_id)
            metadata = dict(record.metadata)
            metadata["server_salt"] = salt
            return replace(record, metadata=metadata)

        await self._storage._commit_update(persist, preserve_peers=True)
        if self._latest_server_salt == salt:
            self._salt_dirty = False
        record_metric("client.server_salt_persisted", 1)

    async def _transfer_pool(self, *, kind: str, lane_count: int, dc_id: int) -> _MediaSenderPool | None:
        """Parallelize only dedicated file endpoints, sharing the regular connection otherwise

        Args:
            kind: Transfer direction used for the dedicated file pool.
            lane_count: Requested number of connections to a file-only endpoint.
            dc_id: Logical Telegram data center identifier.
        """
        if self._sender_factory is None:
            record = await self._session_without_peers()
            option = await self._routes.option(record, dc_id, media=True)
            if not option.media_only:
                if dc_id == (record.dc_id or self.config.dc_id):
                    return None
                # All regular calls to a foreign DC share its single authorized RPC connection
                kind, lane_count = "stats", 1
        return await self._get_media_pool(kind=kind, lane_count=lane_count, dc_id=dc_id)

    async def _get_media_pool(self, *, kind: str, lane_count: int, dc_id: int | None = None) -> _MediaSenderPool:
        """Return the grow-only sender pool for a transfer direction and datacenter.

        Args:
            kind: Connection pool for downloads, uploads or redirected statistics requests.
            lane_count: Minimum number of lanes the grow-only pool must provide.
            dc_id: Explicit media datacenter or ``None`` to use the session's current datacenter.
        """
        target_dc = dc_id if dc_id is not None else await self._current_dc_id()
        # Pools are keyed by (kind, dc) only: asking for a different lane count
        # resizes the existing pool instead of building a disjoint socket set.
        key = (kind, target_dc)
        if key not in self._media_pools:
            record = await self._session_without_peers()
            await self._routes.option(record, target_dc, media=kind != "stats")
        async with self._media_pools_lock:
            pool = self._media_pools.get(key)
            if pool is not None:
                pool.ensure_lanes(lane_count)
                record_metric(
                    "client.media_lane_pool_reused",
                    1,
                    attributes={"kind": kind, "dc_id": target_dc, "lanes": lane_count},
                )
                return pool
            pool = _MediaSenderPool(self, lane_count, kind=kind, dc_id=target_dc)
            self._media_pools[key] = pool
            return pool

    async def _current_dc_id(self) -> int:
        """Return the session's migrated datacenter ID or the configured initial value."""
        record = await self._session_without_peers()
        return record.dc_id or self.config.dc_id

    async def _close_media_pools(self) -> None:
        """Detach and close every media sender pool concurrently."""
        async with self._media_pools_lock:
            pools = tuple(self._media_pools.values())
            self._media_pools.clear()
        if pools:
            results = await asyncio.gather(*(pool.close() for pool in pools), return_exceptions=True)
            for result in results:
                if isinstance(result, BaseException):
                    raise result

    async def _get_cdn_sender(self, dc_id: int) -> RawSender:
        """Return a cached sender authenticated specifically for a Telegram CDN datacenter.

        Args:
            dc_id: CDN datacenter from an ``upload.fileCdnRedirect`` response.
        """
        async with self._cdn_sender_lock:
            sender = self._cdn_senders.get(dc_id)
            if sender is not None and _sender_is_usable(sender):
                return sender
            if sender is not None:
                self._cdn_senders.pop(dc_id, None)
                with suppress(BaseException):
                    await sender.disconnect()
            sender = await self._build_cdn_sender(dc_id)
            self._cdn_senders[dc_id] = sender
            return sender

    async def _drop_cdn_sender(self, dc_id: int, expected: RawSender) -> None:
        """Detach and close one failed CDN sender without removing a replacement.

        Args:
            dc_id: CDN datacenter whose sender may have failed.
            expected: Exact failed sender instance eligible for removal.
        """
        async with self._cdn_sender_lock:
            if self._cdn_senders.get(dc_id) is expected:
                self._cdn_senders.pop(dc_id, None)
        await expected.disconnect()

    async def _close_cdn_senders(self) -> None:
        """Detach and close every independently authenticated CDN sender."""
        async with self._cdn_sender_lock:
            senders = tuple(self._cdn_senders.values())
            self._cdn_senders.clear()
        if senders:
            results = await asyncio.gather(*(sender.disconnect() for sender in senders), return_exceptions=True)
            for result in results:
                if isinstance(result, BaseException):
                    raise result

    async def _build_cdn_sender(self, dc_id: int) -> RawSender:
        """Build a sender using Telegram's CDN endpoint and CDN-specific RSA key.

        Args:
            dc_id: CDN datacenter selected by the file redirect.
        """
        if self._sender_factory is not None:
            return await build_sender_from_session(
                self.config,
                self._storage,
                self._sender_factory,
                fresh_session_id=True,
                dc_id_override=dc_id,
                allow_media_only=True,
                require_cdn=True,
            )
        auth_key, server_salt = await self._ensure_cdn_dc_auth(dc_id)
        return await build_sender_from_session(
            self.config,
            self._storage,
            fresh_session_id=True,
            server_salt_override=server_salt,
            dc_id_override=dc_id,
            auth_key_override=auth_key,
            allow_media_only=True,
            require_cdn=True,
        )

    async def _ensure_cdn_dc_auth(self, dc_id: int) -> tuple[bytes, int]:
        """Exchange or reuse runtime-only auth material for one CDN datacenter.

        Args:
            dc_id: CDN datacenter whose public key and endpoint must be used.
        """
        cached = self._cdn_auth_cache.get(dc_id)
        if cached is not None:
            return cached
        config = await self.invoke(functions.HelpGetCdnConfig(), retry=True)
        if not isinstance(config, types.CdnConfig):
            raise InvalidDatacenter(f"help.getCdnConfig returned {type(config).__name__}")
        rsa_keys = tuple(
            rsa_key_from_pem(item.public_key)
            for item in config.public_keys
            if isinstance(item, types.CdnPublicKey) and item.dc_id == dc_id
        )
        if not rsa_keys:
            raise InvalidDatacenter(f"no CDN public key for dc_id={dc_id}")
        record = await self._session_without_peers()
        option = await self._routes.option(record, dc_id, media=True, cdn=True)
        transport = UnencryptedAuthKeyTransport(
            ConnectionEndpoint.from_dc(option, test_mode=self.config.test_mode), self.config
        )
        try:
            result = await AuthKeyExchange(
                transport,
                dc_id=dc_id,
                rsa_keys=rsa_keys,
                test_mode=self.config.test_mode,
                media_only=option.media_only and not option.cdn,
            ).create_auth_key()
        finally:
            await transport.close()
        auth = (result.auth_key, result.server_salt)
        self._cdn_auth_cache[dc_id] = auth
        record_metric("client.cdn_dc_auth", 1, attributes={"dc_id": dc_id})
        return auth

    async def _build_media_sender(self, dc_id: int) -> RawSender:
        """Build a media-lane sender for ``dc_id`` (same-DC or cross-DC).

        Args:
            dc_id: Target datacenter that hosts the media lane.
        """
        session_generation = self._session_generation
        session_dc = await self._current_dc_id()
        if dc_id == session_dc:
            return await build_sender_from_session(
                self._origin_config(),
                self._storage,
                self._sender_factory,
                fresh_session_id=True,
                allow_media_only=True,
                server_salt_override=self._latest_server_salt,
                on_salt_change=lambda salt: self._on_salt_change(salt, session_generation=session_generation),
            )
        return await self._build_foreign_media_sender(dc_id, session_generation=session_generation)

    async def _build_foreign_media_sender(
        self,
        dc_id: int,
        *,
        session_generation: int | None = None,
        allow_media_only: bool = True,
        regenerate: bool = True,
    ) -> RawSender:
        """Build a foreign-DC sender with its own auth key and imported authorization.

        Store foreign-DC auth material alongside the main session without replacing its active DC or key.

        Args:
            dc_id: Foreign media datacenter requiring its own key and imported authorization.
            session_generation: Account generation captured before resolving the media DC
            allow_media_only: Whether the sender may connect to an endpoint reserved for files.
            regenerate: Allow one fresh permanent key exchange after an old binding is explicitly rejected.
        """
        auth_key_override: bytes | None = None
        server_salt: int | None = None
        if session_generation is None:
            session_generation = self._session_generation
        if self._sender_factory is None:
            auth_key_override, server_salt = await self._ensure_media_dc_auth(dc_id, allow_media_only=allow_media_only)
            if allow_media_only and self._authorized_media_keys.get(dc_id) != auth_key_override:
                record = await self._session_without_peers()
                if select_dc_option(
                    record.dc_options,
                    dc_id,
                    allow_media_only=True,
                    prefer_ipv6=bool(record.metadata.get("force_try_ipv6")),
                    transport=self.config.transport,
                ).media_only and any(
                    item.id == dc_id and not (item.cdn or item.media_only or item.tcpo_only)
                    for item in record.dc_options
                ):
                    # Authorize on the foreign RPC endpoint before issuing file-only traffic
                    pool = await self._get_media_pool(kind="stats", lane_count=1, dc_id=dc_id)
                    await pool._lanes[0].ensure_sender()
                    auth_key_override, server_salt = await self._ensure_media_dc_auth(dc_id)
        try:
            sender = await build_sender_from_session(
                self._origin_config(),
                self._storage,
                self._sender_factory,
                fresh_session_id=True,
                server_salt_override=server_salt,
                on_salt_change=lambda salt: self._on_media_dc_salt(
                    dc_id, salt, session_generation=session_generation, auth_key=auth_key_override
                ),
                dc_id_override=dc_id,
                auth_key_override=auth_key_override,
                allow_media_only=allow_media_only,
            )
        except _RejectedPermanentKey as exc:
            await self._invalidate_sender_auth(exc.identity, cdn=False)
            if not regenerate or session_generation != self._session_generation:
                raise
            return await self._build_foreign_media_sender(
                dc_id, session_generation=session_generation, allow_media_only=allow_media_only, regenerate=False
            )
        try:
            if auth_key_override is None:
                # Custom senders need not share a key across connections
                await self._import_media_authorization(sender, dc_id)
            else:
                lock = self._media_import_locks.setdefault(dc_id, asyncio.Lock())
                async with lock:
                    self._check_media_key(dc_id, auth_key_override, session_generation)
                    if self._authorized_media_keys.get(dc_id) != auth_key_override:
                        await self._import_media_authorization(sender, dc_id)
                        self._check_media_key(dc_id, auth_key_override, session_generation)
                        self._authorized_media_keys[dc_id] = auth_key_override
                    else:
                        record_metric("client.media_auth_reused", 1, attributes={"target_dc_id": dc_id})
        except BaseException as exc:
            await _complete_migration_cleanup(sender.disconnect(), primary_error=exc)
            raise
        return sender

    def _check_media_key(self, dc_id: int, auth_key: bytes, generation: int) -> None:
        """Reject a lane overtaken by key invalidation or session replacement during authorization

        Args:
            dc_id: Logical Telegram data center identifier.
            auth_key: Foreign key associated with the sender under construction.
            generation: Login generation captured before the asynchronous operation.
        """
        cached = self._dc_auth_cache.get(dc_id)
        if self._session_generation != generation or cached is None or cached[0] != auth_key:
            raise AuthKeyNotFound("foreign authorization key changed during lane setup")

    async def _ensure_media_dc_auth(self, dc_id: int, *, allow_media_only: bool = True) -> tuple[bytes, int]:
        """Return persisted or newly exchanged auth material for a foreign media datacenter.

        Persist the key and salt in the selected storage backend's per-DC metadata. Media lanes reuse them without replacing the active key. Main-session migration may activate them separately.

        Args:
            dc_id: Foreign media datacenter whose auth key and salt are loaded or exchanged.
            allow_media_only: Whether a new key exchange may use a file-only endpoint.
        """
        cached = self._dc_auth_cache.get(dc_id)
        if cached is not None:
            return cached
        # A refresh can invalidate a rejected origin key, so never await it while holding the auth lock
        record = await self._session_without_peers()
        if record.dc_options and self._sender_factory is None and _stored_dc_auth(record.metadata, dc_id) is None:
            await self._routes.option(record, dc_id, media=allow_media_only)
        async with self._dc_auth_lock:
            cached = self._dc_auth_cache.get(dc_id)
            if cached is not None:
                return cached
            record = await self._session_without_peers()
            stored = _stored_dc_auth(record.metadata, dc_id)
            if stored is not None:
                self._dc_auth_cache[dc_id] = stored
                record_metric("client.media_dc_auth_reused", 1, attributes={"dc_id": dc_id})
                return stored
            if not record.dc_options:
                raise InvalidDatacenter(f"no DC options stored for dc_id={dc_id}")
            try:
                option = select_dc_option(
                    record.dc_options,
                    dc_id,
                    prefer_ipv6=bool(record.metadata.get("force_try_ipv6")),
                    transport=self.config.transport,
                )
            except ValueError:
                if not allow_media_only:
                    raise
                option = select_dc_option(
                    record.dc_options,
                    dc_id,
                    allow_media_only=True,
                    prefer_ipv6=bool(record.metadata.get("force_try_ipv6")),
                    transport=self.config.transport,
                )
            started = time.perf_counter()
            transport = UnencryptedAuthKeyTransport(
                ConnectionEndpoint.from_dc(option, test_mode=self.config.test_mode), self.config
            )
            try:
                result = await AuthKeyExchange(
                    transport,
                    dc_id=dc_id,
                    rsa_keys=telegram_rsa_public_keys(test_mode=self.config.test_mode),
                    test_mode=self.config.test_mode,
                    media_only=option.media_only and not option.cdn,
                ).create_auth_key()
            finally:
                await transport.close()
            auth = (result.auth_key, result.server_salt)

            def persist(payload: Mapping[str, Any] | None) -> SessionRecord:
                """Persist foreign-DC auth material alongside existing session metadata.

                Args:
                    payload: Current session payload whose ``dc_auth`` metadata is extended.
                """
                current = load_session_record(payload, self.config.dc_id)
                metadata = dict(current.metadata)
                dc_auth = dict(cast(Mapping[str, Any], metadata.get("dc_auth") or {}))
                dc_auth[str(dc_id)] = {"key": result.auth_key, "salt": result.server_salt, "created_at": time.time()}
                metadata["dc_auth"] = dc_auth
                return replace(current, metadata=metadata)

            await self._storage._commit_update(persist, preserve_peers=True)
            self._dc_auth_cache[dc_id] = auth
            _emit_client_event("client.media_dc_auth", started, outcome="success", target_dc_id=dc_id)
            return auth

    async def _import_media_authorization(self, sender: RawSender, dc_id: int) -> None:
        """Export authorization from the main DC and import it into a foreign media sender.

        Args:
            sender: Fresh foreign-DC sender that receives the exported authorization.
            dc_id: Foreign datacenter for which main-session authorization is exported.
        """
        exported = await AuthService(self.config, self._storage, self.invoke).export_authorization(dc_id)
        record_metric("client.media_auth_exports", 1, attributes={"target_dc_id": dc_id})
        await self._import_exported_authorization(sender, exported, dc_id)

    async def _import_exported_authorization(
        self, sender: RawSender, exported: types.AuthExportedAuthorization, dc_id: int
    ) -> None:
        """Import one already-exported authorization into a target-DC sender.

        Args:
            sender: Target sender receiving the authorization.
            exported: Source-DC authorization export to import.
            dc_id: Target datacenter used for metrics and diagnostics.
        """
        started = time.perf_counter()
        request = functions.AuthImportAuthorization(id=exported.id, bytes=exported.bytes)
        wrapped = self._prepare_sender_request(sender, request, without_updates=True)
        raw_result = await sender.request(
            wrapped, content_related=True, retry_safe=False, request_timeout=self.config.request_timeout
        )
        if not isinstance(sender, MTProtoSender):
            mark_sender_initialized(sender)
        authorization = decode_rpc_response(raw_result, request, max_output_size=self.config.transport.max_payload_size)
        if not isinstance(authorization, types.AuthAuthorization):
            raise Unauthorized("foreign authorization import did not authorize the sender")
        record_metric("client.media_auth_imports", 1, attributes={"target_dc_id": dc_id})
        _emit_client_event("client.media_auth_import", started, outcome="success", target_dc_id=dc_id)

    def _prepare_sender_request(
        self, sender: RawSender, request: object, *, without_updates: bool, cdn: bool = False
    ) -> object:
        """Prepare initialization for custom senders or install the per-connection initializer on managed senders.

        Args:
            sender: Sender that will transmit the request.
            request: Raw Telegram method or invocation envelope.
            without_updates: Whether this connection should suppress update delivery.
            cdn: Omit personal device details and wrapper methods unsupported by CDN endpoints.
        """
        managed = isinstance(sender, MTProtoSender)
        if (managed and sender.prepare_request is not None) or (not managed and not sender_needs_init(sender)):
            return request
        suppress_updates = not cdn and (without_updates or not self._updates_enabled)
        config = (
            replace(self.config, device=DeviceInfo(device_model="n/a", system_version="n/a", app_version="0"))
            if cdn
            else self.config
        )
        if managed:
            sender.prepare_request = partial(wrap_raw_request, config=config, without_updates=suppress_updates)
            return request
        return wrap_raw_request(request, config, without_updates=suppress_updates)

    def _on_media_dc_salt(
        self, dc_id: int, server_salt: int, *, session_generation: int | None = None, auth_key: bytes | None = None
    ) -> None:
        """Update the in-memory salt for an already cached foreign media key.

        Args:
            dc_id: Foreign media datacenter whose cached key may be present.
            server_salt: Newly observed salt associated with that datacenter's key.
            session_generation: Sender's account generation, when called by a sender callback
            auth_key: Key used by the sender, if managed by this client.
        """
        if session_generation is not None and session_generation != self._session_generation:
            return
        cached = self._dc_auth_cache.get(dc_id)
        if cached is not None and (auth_key is None or cached[0] == auth_key):
            self._dc_auth_cache[dc_id] = (cached[0], server_salt)


def _has_login(record: SessionRecord) -> bool:
    """Distinguish a valid local login from an unbound MTProto key or a cached user alone

    Args:
        record: Loaded session containing the account identity, connection options and metadata.
    """
    return record.auth_key is not None and (
        record.user is not None
        or (
            record.metadata.get("session_import_format") == "telethon-v1"
            and not record.metadata.get("update_state_bootstrap_required")
        )
    )


def _message_random_id(random_id: int | None) -> int:
    """Validate a caller-supplied Telegram deduplication ID before lookup or upload

    Args:
        random_id: Explicit client message identifier or None to generate one.
    """
    if random_id is None:
        return make_random_id()
    if type(random_id) is not int or not -(1 << 63) <= random_id < 1 << 63 or not random_id:
        raise ValueError("random_id must be a nonzero signed 64-bit integer")
    return random_id


_SEND_MESSAGE_OPTION_DEFAULTS: dict[str, object] = {
    "no_webpage": False,
    "silent": False,
    "background": False,
    "clear_draft": False,
    "noforwards": False,
    "update_stickersets_order": False,
    "invert_media": False,
    "allow_paid_floodskip": False,
    "reply_to": None,
    "reply_markup": None,
    "schedule_date": None,
    "schedule_repeat_period": None,
    "rich_message": None,
    "send_as": None,
    "quick_reply_shortcut": None,
    "effect": None,
    "allow_paid_stars": None,
    "suggested_post": None,
}


def _stored_dc_auth(metadata: Mapping[str, Any], dc_id: int) -> tuple[bytes, int] | None:
    """Extract validated 256-byte foreign-DC auth material from session metadata.

    Args:
        metadata: Session metadata that may contain serialized per-DC keys and salts.
        dc_id: Foreign datacenter whose entry is requested.
    """
    dc_auth = metadata.get("dc_auth")
    if not isinstance(dc_auth, Mapping):
        return None
    entry = dc_auth.get(str(dc_id))
    if not isinstance(entry, Mapping):
        return None
    key = entry.get("key")
    if not isinstance(key, bytes | bytearray) or len(key) != 256:
        return None
    salt = entry.get("salt", 0)
    return (bytes(key), int(salt) if isinstance(salt, int) else 0)


def _resolve_media_dc_id(media: object) -> int | None:
    """The DC hosting this media, when the media object knows it.

    Args:
        media: Normalized media, raw media or compatible file ID to inspect.
    """
    resolved: Media | None
    if isinstance(media, Media):
        resolved = media
    elif is_file_id(media):
        try:
            resolved = media_from_file_id(media)
        except (ValueError, TypeError):
            return None
    else:
        resolved = media_from_raw(media)
    if resolved is None:
        return None
    return resolved.dc_id


def _first_ack(callback: Callable[[QuickAckReceipt], None]) -> Callable[[QuickAckReceipt], None]:
    """Report only the first receipt across attempts and datacenter redirects

    Args:
        callback: Application callback for this logical request.
    """
    delivered = False

    def deliver(receipt: QuickAckReceipt) -> None:
        """Forward a receipt once, even if the callback raises

        Args:
            receipt: Transport acknowledgement of one of this request's attempts.
        """
        nonlocal delivered
        if not delivered:
            delivered = True
            callback(receipt)

    return deliver


def _sender_auth_identity(sender: RawSender) -> tuple[int, bytes] | None:
    """Snapshot optional DC and encryption-key provenance without consulting mutable session storage.

    Args:
        sender: Built-in or compatible sender exposing ``auth_key_dc_id`` and ``state.auth_key``.
    """
    dc_id = getattr(sender, "auth_key_dc_id", None)
    key = (
        sender.permanent_key
        if isinstance(sender, _TemporarySender)
        else getattr(getattr(sender, "state", None), "auth_key", None)
    )
    if type(dc_id) is not int or dc_id <= 0 or not isinstance(key, bytes | bytearray | memoryview) or len(key) != 256:
        return None
    return dc_id, bytes(key)


def _decode_pushed_payload(
    data: bytes | memoryview, *, max_output_size: int = DEFAULT_GZIP_MAX_OUTPUT_SIZE
) -> object | None:
    """Decode nested gzip service payloads and return one complete TL update object.

    Raises:
        TLCodecError: If a decoded object leaves trailing payload bytes.
        ProtocolValidationError: If gzip expansion or nesting exceeds its decoding bound.

    Args:
        data: Encoded pushed-message body, possibly wrapped in one or more gzip service envelopes.
        max_output_size: Maximum cumulative decompressed bytes, defaulting to 16 MiB.
    """
    body = decode_message_body(data)
    depth = 0
    while isinstance(body, GzipPacked):
        if depth == MAX_GZIP_WRAPPER_DEPTH:
            raise ProtocolValidationError("gzip_wrapper_depth", context={"maximum": MAX_GZIP_WRAPPER_DEPTH})
        unpacked = body.unpack(max_output_size=max_output_size)
        max_output_size -= len(unpacked)
        body = decode_message_body(unpacked)
        depth += 1
    if isinstance(body, bytes | bytearray | memoryview):
        value, offset = decode_object(memoryview(body) if isinstance(body, bytearray) else body, 0)
        if offset != len(body):
            raise TLCodecError("pushed update payload has trailing bytes")
        return value
    # Residual service traffic is already handled (and acked) at the sender level.
    return None


def _send_message_options(kwargs: dict[str, Any]) -> dict[str, Any]:
    """Validate and fill Telegram send-message keyword defaults.

    Raises:
        TypeError: If unsupported option names are supplied.

    Args:
        kwargs: Caller-provided send-message options to validate and merge with defaults.
    """
    unknown = sorted(set(kwargs) - set(_SEND_MESSAGE_OPTION_DEFAULTS))
    if unknown:
        raise TypeError(f"unsupported send_message options: {', '.join(unknown)}")
    return {name: kwargs.get(name, default) for name, default in _SEND_MESSAGE_OPTION_DEFAULTS.items()}


_SEND_MEDIA_OPTION_DEFAULTS: dict[str, object] = {
    "silent": False,
    "background": False,
    "clear_draft": False,
    "noforwards": False,
    "update_stickersets_order": False,
    "invert_media": False,
    "allow_paid_floodskip": False,
    "reply_to": None,
    "reply_markup": None,
    "schedule_date": None,
    "schedule_repeat_period": None,
    "send_as": None,
    "quick_reply_shortcut": None,
    "effect": None,
    "allow_paid_stars": None,
    "suggested_post": None,
}

_SEND_FILE_OPTION_DEFAULTS: dict[str, object] = {
    "caption": "",
    "parse_mode": None,
    "random_id": None,
    "entities": None,
    "file_name": None,
    "mime_type": None,
    "as_photo": False,
    "streaming": False,
    "force_file": True,
    "spoiler": False,
    "ttl_seconds": None,
    "attributes": None,
    "thumb": None,
    "stickers": None,
    "video_cover": None,
    "video_timestamp": None,
    "nosound_video": False,
    "part_size": DEFAULT_CHUNK_SIZE,
    "concurrency": DEFAULT_UPLOAD_CONCURRENCY,
    "progress": None,
    "file_id": None,
    "max_retries": 2,
    "max_buffer_size": None,
    "request_timeout": None,
    "flood_sleep_threshold": None,
    "retry": None,
    "quick_ack": False,
    "quick_ack_callback": None,
    "media_lanes": 2,
    "upload_limit_parts": None,
}

_DOWNLOAD_MEDIA_OPTION_DEFAULTS: dict[str, object] = {
    "offset": 0,
    "limit": None,
    # Six concurrent parts across two default lanes overlap latency within the media layer's byte window
    "part_size": DEFAULT_DOWNLOAD_PART_SIZE,
    "resume": False,
    "progress": None,
    "precise": False,
    "cdn_supported": True,
    "total_size": None,
    "request_timeout": None,
    "max_retries": 2,
    "flood_sleep_threshold": 30,
    "max_buffer_size": None,
    "concurrency": DEFAULT_DOWNLOAD_CONCURRENCY,
    "adaptive_concurrency": True,
    "launch_stagger": True,
    "max_in_flight_bytes": None,
    "adaptive_part_size": True,
    "max_part_size": MAX_DOWNLOAD_CHUNK_SIZE,
    "range_cache": None,
    "range_cache_key": None,
    "range_cache_max_bytes": None,
    "read_ahead_bytes": 0,
    "verify_plain_hashes": False,
    "file_reference_refresher": None,
    "media_lanes": 2,
    "multi_session": False,
}


def _send_file_options(kwargs: dict[str, Any]) -> dict[str, Any]:
    """Validate, normalize and split upload and send-media keyword options.

    Raises:
        TypeError: If unsupported option names are supplied.

    Args:
        kwargs: Caller-provided file-upload and send-media options to validate, coerce and split.
    """
    known = set(_SEND_FILE_OPTION_DEFAULTS) | set(_SEND_MEDIA_OPTION_DEFAULTS)
    unknown = sorted(set(kwargs) - known)
    if unknown:
        raise TypeError(f"unsupported send_file options: {', '.join(unknown)}")
    options = {name: kwargs.get(name, default) for name, default in _SEND_FILE_OPTION_DEFAULTS.items()}
    options["caption"] = str(options["caption"] or "")
    if options["file_name"] is not None:
        options["file_name"] = str(options["file_name"])
    if options["mime_type"] is not None:
        options["mime_type"] = str(options["mime_type"])
    options["part_size"] = int(options["part_size"])
    options["concurrency"] = int(options["concurrency"])
    options["max_retries"] = int(options["max_retries"])
    if options["upload_limit_parts"] is not None and options["upload_limit_parts"] != "app_config":
        options["upload_limit_parts"] = int(options["upload_limit_parts"])
    if options["media_lanes"] is not None:
        options["media_lanes"] = int(options["media_lanes"])
    options["send_options"] = {name: kwargs.get(name, default) for name, default in _SEND_MEDIA_OPTION_DEFAULTS.items()}
    return options


def _json_object_int(raw: object, key: str) -> int | None:
    """Return an integer-like key from a raw Telegram JSON object, if present.

    Args:
        raw: Raw Telegram JSON value expected to be a ``JsonObject``.
        key: Object key whose numeric or decimal-string value is requested.
    """
    if not isinstance(raw, types.JsonObject):
        return None
    for item in raw.value:
        if not isinstance(item, types.JsonObjectValue) or item.key != key:
            continue
        value = item.value
        if isinstance(value, types.JsonNumber):
            return int(value.value)
        if isinstance(value, types.JsonString):
            with suppress(ValueError):
                return int(value.value)
    return None


def _iter_result_messages(result: object) -> tuple[object, ...]:
    """Return a tuple view of a response's list or tuple ``messages`` attribute.

    Args:
        result: Raw RPC response inspected for its optional ``messages`` attribute.
    """
    messages = getattr(result, "messages", ())
    if isinstance(messages, tuple):
        return messages
    if isinstance(messages, list):
        return tuple(messages)
    return ()


def _download_media_options(kwargs: dict[str, Any]) -> dict[str, Any]:
    """Validate and normalize public download keyword options.

    Raises:
        TypeError: If unsupported option names are supplied.

    Args:
        kwargs: Caller-provided download options to validate, fill and coerce.
    """
    unknown = sorted(set(kwargs) - set(_DOWNLOAD_MEDIA_OPTION_DEFAULTS))
    if unknown:
        raise TypeError(f"unsupported download_media options: {', '.join(unknown)}")
    options = {name: kwargs.get(name, default) for name, default in _DOWNLOAD_MEDIA_OPTION_DEFAULTS.items()}
    options["offset"] = int(options["offset"])
    if options["limit"] is not None:
        options["limit"] = int(options["limit"])
    options["part_size"] = int(options["part_size"])
    if options["max_in_flight_bytes"] is not None:
        options["max_in_flight_bytes"] = int(options["max_in_flight_bytes"])
    options["adaptive_part_size"] = bool(options["adaptive_part_size"])
    options["max_part_size"] = int(options["max_part_size"])
    if options["range_cache_max_bytes"] is None:
        options["range_cache_max_bytes"] = 64 * 1024 * 1024
    else:
        options["range_cache_max_bytes"] = int(options["range_cache_max_bytes"])
    options["read_ahead_bytes"] = int(options["read_ahead_bytes"])
    options["verify_plain_hashes"] = bool(options["verify_plain_hashes"])
    options["max_retries"] = int(options["max_retries"])
    if options["flood_sleep_threshold"] is not None:
        options["flood_sleep_threshold"] = int(options["flood_sleep_threshold"])
    options["concurrency"] = int(options["concurrency"])
    options["adaptive_concurrency"] = bool(options["adaptive_concurrency"])
    options["launch_stagger"] = bool(options["launch_stagger"])
    options["multi_session"] = bool(options["multi_session"])
    if options["media_lanes"] is not None:
        options["media_lanes"] = int(options["media_lanes"])
    return options


def _media_lane_count(configured: Any, concurrency: Any) -> int:
    """Resolve an explicit lane count or derive it from concurrency.

    Raises:
        ValueError: If the resolved count is negative.

    Args:
        configured: Explicit media-lane setting or ``None`` to derive from concurrency.
        concurrency: Concurrent-request setting used when no explicit lane count is supplied.
    """
    lanes = max(1, int(concurrency)) if configured is None else int(configured)
    if lanes < 0:
        raise ValueError("media_lanes must be non-negative")
    return lanes


def _resolve_download_total_size(media: object, configured: object) -> int | None:
    """Prefer configured byte size, otherwise derive it from normalized or encoded media.

    Args:
        media: Normalized media, raw media or compatible file ID whose size may be known.
        configured: Explicit size override, if supplied.
    """
    if configured is not None:
        return int(cast(Any, configured))
    resolved = (
        media if isinstance(media, Media) else media_from_file_id(media) if is_file_id(media) else media_from_raw(media)
    )
    return resolved.size if resolved is not None else None


def _emit_multi_session_ignored(reason: str, **fields: object) -> None:
    """Record why an optional multi-session download was not selected.

    Args:
        reason: Stable code describing why multi-session transfer was unavailable.
        **fields: Additional structured telemetry fields associated with the decision.
    """
    emit_event(
        _LOGGER, logging.ERROR, "client.download_media.multi_session_ignored", outcome="error", reason=reason, **fields
    )


def _message_id_tuple(message_ids: int | Iterable[int]) -> tuple[int, ...]:
    """Normalize one or many message IDs to a nonempty integer tuple.

    Raises:
        ValueError: If the iterable is empty.

    Args:
        message_ids: One ID or iterable of IDs to normalize to a nonempty integer tuple.
    """
    ids = (int(message_ids),) if isinstance(message_ids, int) else tuple(int(message_id) for message_id in message_ids)
    if not ids:
        raise ValueError("message_ids must not be empty")
    return ids


def _uploaded_input_media(input_file: object, options: dict[str, Any]) -> object:
    """Build the raw photo or document media request payload for an uploaded file.

    Args:
        input_file: Uploaded-file object referenced by the generated input-media payload.
        options: Normalized send-file options controlling media kind, attributes and flags.
    """
    if options["as_photo"]:
        return types.InputMediaUploadedPhoto(
            file=input_file,
            spoiler=bool(options["spoiler"]),
            stickers=_optional_tuple(options["stickers"]),
            ttl_seconds=options["ttl_seconds"],
        )
    file_name = str(getattr(input_file, "name", None) or options["file_name"] or "file")
    attributes = _document_attributes(options["attributes"], file_name)
    mime_type = options["mime_type"] or mimetypes.guess_type(file_name)[0]
    return types.InputMediaUploadedDocument(
        nosound_video=bool(options["nosound_video"]),
        force_file=bool(options["force_file"]),
        spoiler=bool(options["spoiler"]),
        file=input_file,
        thumb=options["thumb"],
        mime_type=str(mime_type or "application/octet-stream"),
        attributes=attributes,
        stickers=_optional_tuple(options["stickers"]),
        video_cover=options["video_cover"],
        video_timestamp=options["video_timestamp"],
        ttl_seconds=options["ttl_seconds"],
    )


def _document_attributes(attributes: object, file_name: str) -> tuple[object, ...]:
    """Normalize explicit document attributes or add the required filename attribute.

    Args:
        attributes: Explicit scalar or iterable attributes or ``None`` to synthesize a filename attribute.
        file_name: Filename used when a default document filename attribute is required.
    """
    if attributes is None:
        return (types.DocumentAttributeFilename(file_name=file_name),)
    return tuple(attributes) if isinstance(attributes, Iterable) else (attributes,)


def _optional_tuple(value: object) -> tuple[object, ...] | None:
    """Convert a scalar or iterable option to a tuple while preserving ``None``.

    Args:
        value: Optional scalar or iterable option to normalize.
    """
    if value is None:
        return None
    return tuple(value) if isinstance(value, Iterable) else (value,)


def _request_name(request: object) -> str:
    """Return the canonical method name used for telemetry and error context.

    Args:
        request: Generated TL request whose method name is resolved.
    """
    return method_name_for_request(request)


def _validate_imported_session_config(record: SessionRecord, config: ClientConfig) -> None:
    """Reject incompatible Pyrogram session metadata unless the caller opted out.

    Raises:
        ValueError: If imported API ID, test mode or account kind conflicts with client configuration.

    Args:
        record: Imported session record and its source-format metadata.
        config: Destination client configuration used for compatibility checks.
    """
    import_format = record.metadata.get("session_import_format")
    if not isinstance(import_format, str) or not import_format.startswith("pyrogram-"):
        return
    imported_api_id = record.metadata.get("api_id")
    if isinstance(imported_api_id, int) and not isinstance(imported_api_id, bool) and imported_api_id != config.api_id:
        raise ValueError("Pyrogram session API ID does not match ClientConfig; pass allow_mismatch=True to override")
    imported_test_mode = record.metadata.get("test_mode")
    if isinstance(imported_test_mode, bool) and imported_test_mode != config.test_mode:
        raise ValueError("Pyrogram session test mode does not match ClientConfig; pass allow_mismatch=True to override")
    if config.bot_token is not None and record.user is not None and not record.user.is_bot:
        raise ValueError(
            "Pyrogram session account kind does not match bot ClientConfig; pass allow_mismatch=True to override"
        )


def _record_flood_wait_metric(
    error: FloodWait,
    *,
    request: str,
    threshold: int | None,
    action: str,
    source: str,
    attempt: int,
    slept_so_far: float,
) -> None:
    """Record a flood-wait decision with retry and cumulative-sleep context.

    Args:
        error: Flood-wait error containing the server-requested delay.
        request: Canonical request name associated with the wait.
        threshold: Configured maximum automatic wait or ``None`` when not limited here.
        action: Decision label such as ``"sleep"`` or ``"raise"``.
        source: Whether the wait came from server response or local method cache.
        attempt: One-based invocation attempt count.
        slept_so_far: Cumulative automatic sleep seconds before this decision.
    """
    if get_metrics_sink() is None:
        return
    record_metric(
        "rpc.flood_wait_seconds",
        error.seconds,
        unit="s",
        attributes={
            "request": request,
            "wait_seconds": error.seconds,
            "remaining_seconds": error.seconds,
            "threshold": threshold,
            "action": action,
            "source": source,
            "attempt": attempt,
            "slept_so_far_seconds": slept_so_far,
        },
    )


def _emit_client_event(event: str, started: float, *, outcome: str, **fields: object) -> None:
    """Emit a client duration metric and structured event with ``outcome``.

    Args:
        event: Stable event and duration-metric name.
        started: ``perf_counter`` reading taken at operation start.
        outcome: Structured result label controlling log severity.
        **fields: Additional structured event attributes.
    """
    level = logging.ERROR if outcome == "error" else logging.INFO
    metrics_enabled = get_metrics_sink() is not None
    if not metrics_enabled and not _LOGGER.isEnabledFor(level):
        return
    duration_ms = (time.perf_counter() - started) * 1000
    if metrics_enabled:
        record_metric(f"{event}.duration", duration_ms, unit="ms", attributes={"outcome": outcome})
    emit_event(_LOGGER, level, event, outcome=outcome, duration_ms=duration_ms, **fields)


def _emit_rpc_event(
    started: float,
    *,
    outcome: str,
    request: str,
    attempts: int,
    retryable: bool,
    error_type: str | None = None,
    level: int | None = None,
) -> None:
    """Emit RPC duration/error metrics and the corresponding structured invocation event.

    Args:
        started: ``perf_counter`` reading taken before the invocation.
        outcome: Structured result label, with ``"error"`` also incrementing RPC error metrics.
        request: Canonical request name.
        attempts: Number of send attempts completed or attempted.
        retryable: Whether invocation logic considered the request retry-safe.
        error_type: Optional exception classification for an error event.
        level: Optional explicit log level; omitted values are derived from ``outcome``.
    """
    if level is None:
        level = logging.ERROR if outcome == "error" else logging.DEBUG
    metrics_enabled = get_metrics_sink() is not None
    if not metrics_enabled and not _LOGGER.isEnabledFor(level):
        return
    duration_ms = (time.perf_counter() - started) * 1000
    if metrics_enabled:
        record_metric(
            "rpc.duration",
            duration_ms,
            unit="ms",
            attributes={"outcome": outcome, "request": request, "retryable": retryable},
        )
        if outcome == "error":
            record_metric("rpc.errors", 1, attributes={"request": request, "error_type": error_type or "unknown"})
    emit_event(
        _LOGGER,
        level,
        "rpc.invoke",
        outcome=outcome,
        request=request,
        attempts=attempts,
        retryable=retryable,
        error_type=error_type,
        duration_ms=duration_ms,
    )
