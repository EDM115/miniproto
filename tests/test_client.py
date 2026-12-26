from __future__ import annotations

import asyncio
from collections.abc import Callable, Mapping
from dataclasses import replace
from datetime import UTC, datetime
from pathlib import Path
from types import SimpleNamespace
from typing import Any, cast

import pytest

import miniproto.client as client_module
from miniproto import (
    AuthKey,
    Client,
    ClientConfig,
    DCOption,
    EncryptedSQLiteSessionStorage,
    InMemorySessionStorage,
    Media,
    Message,
    NewMessage,
    Peer,
    PeerCacheEntry,
    SessionRecord,
    TransportConfig,
    Unauthorized,
    UpdateState,
    UserIdentity,
    event_loop,
    export_session_string,
)
from miniproto.connection.sender import MTProtoSender
from miniproto.errors import AuthKeyNotFound, FloodWait, ProtocolValidationError, SessionStorageError
from miniproto.invoke import RawSender, build_sender_from_session, load_session_record
from miniproto.mtproto.codec import encode_message_body, gzip_pack
from miniproto.raw import functions, types
from miniproto.session.models import session_record_from_mapping
from miniproto.session.storage import SessionPayload
from miniproto.types import Update


def test_client_config_validates_api_id() -> None:
    with pytest.raises(ValueError, match="api_id"):
        ClientConfig(api_id=0, api_hash="hash")


@pytest.mark.parametrize(
    "name,value",
    [
        ("api_id", True),
        ("max_request_retries", float("nan")),
        ("media_concurrency", 2.5),
        ("media_idle_close", float("inf")),
        ("request_timeout", False),
    ],
)
def test_client_resource_settings_reject_nonfinite_and_wrong_numeric_types(name: str, value: object) -> None:
    kwargs: dict[str, Any] = {"api_id": 1, "api_hash": "hash", name: value}
    with pytest.raises(ValueError, match=name):
        ClientConfig(**kwargs)


@pytest.mark.parametrize(
    "name,value",
    [
        ("mode", "unknown"),
        ("max_payload_size", True),
        ("read_timeout", float("nan")),
        ("reconnect_backoff_initial", float("inf")),
    ],
)
def test_transport_rejects_unsupported_modes_and_invalid_resource_settings(name: str, value: Any) -> None:
    with pytest.raises(ValueError, match=name):
        TransportConfig(**{name: value})


def test_public_api_imports() -> None:
    config = ClientConfig(api_id=1, api_hash="hash", session_storage=InMemorySessionStorage())
    client = Client(config)
    assert not client.is_connected


def test_default_session_storage_requires_key_before_creating_file(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.delenv("MINIPROTO_SESSION_KEY", raising=False)
    session_path = tmp_path / "missing-key.sqlite"

    with pytest.raises(ValueError, match="requires a key"):
        Client(ClientConfig(api_id=1, api_hash="hash", session_path=session_path))

    assert not session_path.exists()


def test_default_session_storage_uses_encrypted_sqlite_from_environment(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setenv("MINIPROTO_SESSION_KEY", "a sufficiently long session key")
    session_path = tmp_path / "configured.sqlite"

    client = Client(ClientConfig(api_id=1, api_hash="hash", session_path=session_path))

    assert isinstance(client._session_storage_backend, EncryptedSQLiteSessionStorage)
    assert client._session_storage_backend.path == session_path
    assert not session_path.exists()


def test_default_client_construction_does_not_create_repository_session_artifact(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("MINIPROTO_SESSION_KEY", "a sufficiently long session key")
    default_path = Path.cwd() / "miniproto.session.sqlite"

    config = ClientConfig(api_id=1, api_hash="hash")
    client = Client(config)

    assert config.session_path == "miniproto.session.sqlite"
    assert isinstance(client._session_storage_backend, EncryptedSQLiteSessionStorage)
    assert client._session_storage_backend.path == Path("miniproto.session.sqlite")
    assert not default_path.exists()


def test_explicit_session_storage_takes_precedence_over_default(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.delenv("MINIPROTO_SESSION_KEY", raising=False)
    storage = InMemorySessionStorage()
    session_path = tmp_path / "must-not-be-created.sqlite"

    client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage, session_path=session_path))

    assert client._session_storage_backend is storage
    assert not session_path.exists()


def test_default_session_storage_rejects_short_environment_key(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("MINIPROTO_SESSION_KEY", "too-short")
    session_path = tmp_path / "short-key.sqlite"

    with pytest.raises(ValueError, match="at least 16 bytes"):
        Client(ClientConfig(api_id=1, api_hash="hash", session_path=session_path))

    assert not session_path.exists()


def test_default_session_storage_uses_stable_sibling_paths(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.setenv("MINIPROTO_SESSION_KEY", "a sufficiently long session key")
    client = Client(ClientConfig(api_id=1, api_hash="hash", session_path=tmp_path / "account.sqlite"))
    storage = client._session_storage_backend
    assert isinstance(storage, EncryptedSQLiteSessionStorage)

    sibling = storage.sibling("download-1")

    assert sibling.path == tmp_path / "account-download-1.sqlite"
    assert not sibling.path.exists()


def test_default_session_storage_survives_client_restart_with_all_domains(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    async def run() -> None:
        monkeypatch.setenv("MINIPROTO_SESSION_KEY", "a sufficiently long session key")
        session_path = tmp_path / "restart.sqlite"
        expected = SessionRecord(
            dc_id=2,
            auth_key=AuthKey(dc_id=2, key=b"auth-key-bytes", key_id=123),
            dc_options=(DCOption(id=2, ip_address="149.154.167.51", port=443),),
            user=UserIdentity(id=42, access_hash=99, username="alice"),
            update_state=UpdateState(pts=10, qts=3, seq=7, date=datetime(2026, 7, 16, tzinfo=UTC)),
            peers=(PeerCacheEntry(id=42, kind="user", access_hash=99, username="alice"),),
            metadata={"server_salt": 456, "dc_auth": {"4": {"key": b"m" * 32, "salt": 789}}},
        )
        first = Client(ClientConfig(api_id=1, api_hash="hash", session_path=session_path))
        await first._storage.save(expected)
        await first._storage.close()

        second = Client(ClientConfig(api_id=1, api_hash="hash", session_path=session_path))
        loaded = await second._storage.load()
        await second._storage.close()

        assert loaded is not None
        assert session_record_from_mapping(loaded) == expected

    event_loop.run(run())


def test_client_lifecycle() -> None:
    async def run() -> None:
        async with Client(ClientConfig(api_id=1, api_hash="hash", session_storage=InMemorySessionStorage())) as client:
            assert client.is_connected
        assert not client.is_connected

    event_loop.run(run())


def test_authorization_uses_session_state() -> None:
    async def run() -> None:
        key = AuthKey(dc_id=2, key=bytes(256))
        account = UserIdentity(id=30)
        storage = InMemorySessionStorage(SessionRecord(auth_key=key))
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        assert not await client.is_authorized()
        await client._storage.save(SessionRecord(user=account))
        assert not await client.is_authorized()
        await client._storage.save(SessionRecord(auth_key=key, user=account))
        assert await client.is_authorized()

    event_loop.run(run())


def test_concurrent_sender_initialization_is_single_flight() -> None:
    async def run() -> None:
        class FakeRawSender:
            @property
            def is_connected(self) -> bool:
                return True

            async def request(
                self,
                body: bytes | object,
                *,
                content_related: bool = True,
                retry_safe: bool,
                request_timeout: float | None = None,
            ) -> object:
                del body, content_related, retry_safe, request_timeout
                return b"ok"

            async def disconnect(self) -> None:
                return None

        created = 0

        async def factory(record: object) -> FakeRawSender:
            nonlocal created
            del record
            created += 1
            await asyncio.sleep(0)
            return FakeRawSender()

        storage = InMemorySessionStorage({"auth_key": b"secret"})
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender_factory = factory
        senders = await asyncio.gather(*(client._ensure_sender() for _ in range(10)))
        assert created == 1
        assert len({id(sender) for sender in senders}) == 1

    event_loop.run(run())


def test_get_me_requires_authorized_session() -> None:
    async def run() -> None:
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=InMemorySessionStorage()))
        with pytest.raises(Unauthorized):
            await client.get_me()

    event_loop.run(run())


def test_update_dispatch_and_iteration() -> None:
    async def run() -> None:
        peer = Peer(id=123, kind="user", access_hash=456)
        message = Message(id=1, peer=peer, text="hello", date=datetime.now(UTC))
        update = NewMessage(message=message)
        seen: list[NewMessage] = []
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=InMemorySessionStorage()))

        @client.on(NewMessage)
        def handle_new_message(event: NewMessage) -> None:
            seen.append(event)

        iterator = client.iter_updates()
        pending = asyncio.create_task(anext(iterator))
        await asyncio.sleep(0)
        await client._emit_new_message(update)
        queued = await pending
        assert queued == update
        assert seen == [update]
        await iterator.aclose()

    event_loop.run(run())


@pytest.mark.parametrize("operation", ["invoke", "media_authorization"])
@pytest.mark.parametrize("limit_delta", [-1, 0])
def test_client_result_decoding_honors_configured_gzip_limit(operation: str, limit_delta: int) -> None:
    async def run() -> None:
        expected = (
            types.NearestDc(country="FR", this_dc=2, nearest_dc=2)
            if operation == "invoke"
            else types.AuthAuthorization(user=types.User(id=42, first_name="Alice"))
        )
        limit = len(expected.serialize()) + limit_delta

        class CompressedSender:
            is_connected = True

            async def request(
                self,
                body: bytes | object,
                *,
                content_related: bool = True,
                retry_safe: bool,
                request_timeout: float | None = None,
            ) -> object:
                del body, content_related, retry_safe, request_timeout
                return gzip_pack(expected)

            async def disconnect(self) -> None:
                return None

        sender = CompressedSender()
        client = Client(
            ClientConfig(
                api_id=1,
                api_hash="hash",
                session_storage=InMemorySessionStorage(),
                transport=TransportConfig(max_payload_size=limit),
            )
        )
        client._sender = sender
        await client.connect()

        async def decode() -> object:
            if operation == "invoke":
                return await client.invoke(functions.HelpGetNearestDc())
            return await client._import_exported_authorization(
                sender, types.AuthExportedAuthorization(id=123, bytes=b"synthetic export"), 4
            )

        try:
            if limit_delta < 0:
                with pytest.raises(ProtocolValidationError, match="gzip_payload_too_large"):
                    await decode()
            else:
                result = await decode()
                assert result == (expected if operation == "invoke" else None)
        finally:
            await client.disconnect()

    event_loop.run(run())


@pytest.mark.parametrize("limit_delta", [-1, 0])
def test_decode_pushed_payload_honors_expansion_limit(limit_delta: int) -> None:
    update = types.UpdateShortMessage(id=1, user_id=42, message="hello", pts=1, pts_count=1, date=100)
    payload = encode_message_body(gzip_pack(update))
    limit = len(update.serialize()) + limit_delta
    if limit_delta < 0:
        with pytest.raises(ProtocolValidationError, match="gzip_payload_too_large"):
            client_module._decode_pushed_payload(payload, max_output_size=limit)
    else:
        assert client_module._decode_pushed_payload(payload, max_output_size=limit) == update


@pytest.mark.parametrize("wrappers", [16, 17])
def test_decode_pushed_payload_bounds_nested_wrappers(wrappers: int) -> None:
    update = types.UpdateShortMessage(id=1, user_id=42, message="hello", pts=1, pts_count=1, date=100)
    wrapped = update
    for _ in range(wrappers):
        wrapped = gzip_pack(wrapped)
    payload = encode_message_body(wrapped)
    if wrappers > 16:
        with pytest.raises(ProtocolValidationError, match="gzip_wrapper_depth"):
            client_module._decode_pushed_payload(payload)
    else:
        assert client_module._decode_pushed_payload(payload) == update


@pytest.mark.parametrize("limit_delta", [-1, 0])
def test_receive_dispatch_applies_the_configured_gzip_limit(limit_delta: int) -> None:
    async def run() -> None:
        update = types.UpdateShortMessage(id=1, user_id=42, message="hello", pts=1, pts_count=1, date=100)
        payload = encode_message_body(gzip_pack(update))
        client = Client(
            ClientConfig(
                api_id=1,
                api_hash="hash",
                session_storage=InMemorySessionStorage(),
                transport=TransportConfig(max_payload_size=len(update.serialize()) + limit_delta),
            )
        )

        class OneUpdateSender:
            received = False

            async def recv_message(self) -> object:
                if self.received:
                    raise EOFError("test sender exhausted")
                self.received = True
                return SimpleNamespace(body=payload)

        try:
            with pytest.raises(EOFError, match="test sender exhausted"):
                await client._receive_dispatch_loop(cast(RawSender, OneUpdateSender()))
            queue = client._update_manager._raw_updates
            if limit_delta < 0:
                assert queue.empty()
            else:
                assert queue.get_nowait() == update
                assert queue.empty()
        finally:
            await client.disconnect()

    event_loop.run(run())


OLD_KEY = b"a" * 256


NEW_KEY = b"b" * 256


OLD_FOREIGN_KEY = b"c" * 256


NEW_FOREIGN_KEY = b"d" * 256


OLD_CDN_KEY = b"e" * 256


def account_record(*, old: bool) -> SessionRecord:
    return SessionRecord(
        dc_id=2,
        auth_key=AuthKey(dc_id=2, key=OLD_KEY if old else NEW_KEY, created_at=datetime(2026, 1, 1, tzinfo=UTC)),
        update_state=UpdateState(date=datetime(2026, 1, 1, tzinfo=UTC)),
        user=UserIdentity(id=41 if old else 93),
        dc_options=(
            DCOption(id=2, ip_address="127.0.0.2", port=443),
            DCOption(id=4, ip_address="127.0.0.4", port=443),
            DCOption(id=5, ip_address="127.0.0.5", port=443, cdn=True),
        ),
        metadata={
            "server_salt": 11 if old else 37,
            "dc_auth": {"4": {"key": OLD_FOREIGN_KEY if old else NEW_FOREIGN_KEY, "salt": 19 if old else 43}},
        },
    )


def client_for(storage: InMemorySessionStorage) -> Client:
    return Client(
        ClientConfig(api_id=1, api_hash="synthetic", session_storage=storage, media_idle_close=None),
        _updates_enabled=False,
    )


class AccountSender:
    def __init__(self, record: SessionRecord, *, block_close: bool = False, fail_close: bool = False) -> None:
        assert record.auth_key is not None
        self.key = record.auth_key.key
        self.is_connected = True
        self.closed = False
        self.fail_close = fail_close
        self.close_started = asyncio.Event()
        self.close_release = asyncio.Event()
        if not block_close:
            self.close_release.set()

    async def request(
        self, body: object, *, content_related: bool = True, retry_safe: bool, request_timeout: float | None = None
    ) -> object:
        del body, content_related, retry_safe, request_timeout
        return types.UploadFile(type=types.StorageFileUnknown(), mtime=0, bytes=self.key[:3])

    async def disconnect(self) -> None:
        self.close_started.set()
        await self.close_release.wait()
        self.closed = True
        self.is_connected = False
        if self.fail_close:
            raise OSError("synthetic sender close failure")


async def download(client: Client, interface: str) -> bytes:
    media = Media(
        id=1,
        size=3,
        dc_id=2,
        location=types.InputDocumentFileLocation(id=1, access_hash=2, file_reference=b"synthetic", thumb_size=""),
    )
    options: dict[str, Any] = {"media_lanes": 1, "concurrency": 1, "part_size": 4096, "limit": 3}
    if interface == "download":
        result = await client.download_media(media, **options)
        assert result.data is not None
        return result.data
    iterator = client.iter_download(media, **options)
    try:
        return b"".join([chunk async for chunk in iterator])
    finally:
        await iterator.aclose()


@pytest.mark.parametrize("interface", ["download", "stream"])
def test_disconnected_media_cannot_capture_old_account_before_replacement(interface: str) -> None:
    async def scenario() -> None:
        client = client_for(InMemorySessionStorage(account_record(old=True)))
        built: list[AccountSender] = []

        def factory(record: SessionRecord) -> AccountSender:
            sender = AccountSender(record)
            built.append(sender)
            return sender

        client._sender_factory = factory
        with pytest.raises(ConnectionError, match="connected"):
            await download(client, interface)
        assert built == []
        assert client._media_pools == {}
        await client.import_session_string(export_session_string(account_record(old=False)), replace=True)
        await client.connect()
        try:
            assert await download(client, interface) == b"bbb"
            assert [sender.key for sender in built] == [NEW_KEY]
        finally:
            await client.disconnect()

    asyncio.run(scenario())


def test_concurrent_foreign_lanes_import_once_per_key_and_reauthorize_after_rejection(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(account_record(old=True))
        client = client_for(storage)
        imports = []

        async def authorize(sender: MTProtoSender, dc_id: int) -> None:
            assert dc_id == 4
            imports.append(sender.state.auth_key)
            await asyncio.sleep(0)

        monkeypatch.setattr(client, "_import_media_authorization", authorize)
        lanes = await asyncio.gather(*(client._build_foreign_media_sender(4) for _ in range(8)))
        assert imports == [OLD_FOREIGN_KEY]
        assert len({cast(MTProtoSender, lane).state.session_id for lane in lanes}) == 8
        await client._invalidate_sender_auth((4, OLD_FOREIGN_KEY), cdn=False)
        client._dc_auth_cache[4] = NEW_FOREIGN_KEY, 31
        lanes.append(await client._build_foreign_media_sender(4))
        await client._invalidate_sender_auth((4, OLD_FOREIGN_KEY), cdn=False)
        client._on_media_dc_salt(4, 33, auth_key=OLD_FOREIGN_KEY)
        lanes.append(await client._build_foreign_media_sender(4))
        assert client._dc_auth_cache[4] == (NEW_FOREIGN_KEY, 31)
        assert imports == [OLD_FOREIGN_KEY, NEW_FOREIGN_KEY]
        await asyncio.gather(*(sender.disconnect() for sender in lanes))
        await client.disconnect()

    asyncio.run(scenario())


@pytest.mark.parametrize("reason", ["cancel", "rejection", "invalidate"])
def test_interrupted_foreign_import_does_not_authorize_waiting_lanes(
    monkeypatch: pytest.MonkeyPatch, reason: str
) -> None:
    async def scenario() -> None:
        client = client_for(InMemorySessionStorage(account_record(old=True)))
        entered = asyncio.Event()
        release = asyncio.Event()
        attempts: list[MTProtoSender] = []

        async def authorize(sender: MTProtoSender, dc_id: int) -> None:
            assert dc_id == 4
            attempts.append(sender)
            if len(attempts) == 1:
                entered.set()
                await release.wait()
                if reason == "rejection":
                    raise Unauthorized("import rejected")

        monkeypatch.setattr(client, "_import_media_authorization", authorize)
        first = asyncio.create_task(client._build_foreign_media_sender(4))
        await asyncio.wait_for(entered.wait(), 2)
        second = asyncio.create_task(client._build_foreign_media_sender(4))
        await asyncio.sleep(0)
        if reason == "cancel":
            first.cancel()
        elif reason == "invalidate":
            await client._invalidate_sender_auth((4, OLD_FOREIGN_KEY), cdn=False)
        release.set()
        expected = {"cancel": asyncio.CancelledError, "rejection": Unauthorized, "invalidate": AuthKeyNotFound}
        with pytest.raises(expected[reason]):
            await first
        assert not attempts[0].is_usable
        if reason == "invalidate":
            with pytest.raises(AuthKeyNotFound):
                await second
            client._dc_auth_cache[4] = NEW_FOREIGN_KEY, 31
            sender = await client._build_foreign_media_sender(4)
        else:
            sender = await second
        assert attempts == [attempts[0], sender]
        await sender.disconnect()
        await client.disconnect()

    asyncio.run(scenario())


def test_replacement_discards_cached_credentials_and_ignores_old_salt_callbacks(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(account_record(old=True))
        client = client_for(storage)

        async def skip_export(sender: object, dc_id: int) -> None:
            del sender, dc_id

        monkeypatch.setattr(client, "_import_media_authorization", skip_export)
        main = await client._ensure_sender()
        download_pool = await client._get_media_pool(kind="download", lane_count=1, dc_id=2)
        upload_pool = await client._get_media_pool(kind="upload", lane_count=1, dc_id=4)
        await download_pool.prewarm()
        await upload_pool.prewarm()
        same_dc = download_pool._lanes[0]._sender
        foreign = upload_pool._lanes[0]._sender
        cdn = await build_sender_from_session(
            client.config,
            client._storage,
            dc_id_override=5,
            auth_key_override=OLD_CDN_KEY,
            server_salt_override=23,
            require_cdn=True,
        )
        client._cdn_senders[5] = cdn
        client._cdn_auth_cache[5] = (OLD_CDN_KEY, 23)
        client._app_config_hash = 123
        client._upload_limit_parts_cache = 555
        client._media_schedulers.configure_download_limits(small_limit=1, large_limit=1)
        client._method_flood_wait_cache.remember(
            functions.HelpGetNearestDc(), FloodWait(123, message="FLOOD_WAIT_123", code=420)
        )
        assert isinstance(main, MTProtoSender)
        assert isinstance(same_dc, MTProtoSender)
        assert isinstance(foreign, MTProtoSender)
        assert isinstance(cdn, MTProtoSender)
        assert main.on_salt_change is not None
        assert same_dc.on_salt_change is not None
        assert foreign.on_salt_change is not None
        old_callbacks = (main.on_salt_change, same_dc.on_salt_change, foreign.on_salt_change)
        old_callbacks[0](71)
        old_salt_task = client._salt_persist_task
        assert old_salt_task is not None
        replacement = account_record(old=False)

        await client.import_session_string(export_session_string(replacement), replace=True)

        assert all(not sender.is_usable for sender in (main, same_dc, foreign, cdn))
        assert old_salt_task.done()
        assert client._sender is None
        assert client._media_pools == {}
        assert client._cdn_senders == {}
        assert client._dc_auth_cache == {}
        assert client._cdn_auth_cache == {}
        assert client._latest_server_salt is None
        assert client._app_config_hash == 0
        assert client._upload_limit_parts_cache is None
        assert client._method_flood_wait_cache.get(functions.HelpGetNearestDc()) is None
        rebuilt_foreign = await client._build_foreign_media_sender(4)
        rebuilt_main = await client._ensure_sender()
        assert isinstance(rebuilt_foreign, MTProtoSender)
        assert isinstance(rebuilt_main, MTProtoSender)
        assert rebuilt_foreign.state.auth_key == NEW_FOREIGN_KEY
        assert rebuilt_foreign.state.server_salt == 43
        assert rebuilt_main.state.auth_key == NEW_KEY
        assert rebuilt_main.state.server_salt == 37
        for callback in old_callbacks:
            callback(999)
        assert client._latest_server_salt is None
        assert client._dc_auth_cache[4] == (NEW_FOREIGN_KEY, 43)
        assert client._salt_persist_task is None
        assert load_session_record(await storage.load(), 2) == replacement
        await rebuilt_foreign.disconnect()
        await client.disconnect()

    asyncio.run(scenario())


@pytest.mark.parametrize("outcome", ["cancel", "failure"])
def test_replacement_drains_all_old_lanes_before_unlocking_lifecycle(outcome: str) -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(account_record(old=True))
        client = client_for(storage)
        pool = await client._get_media_pool(kind="download", lane_count=2, dc_id=2)
        first = AccountSender(account_record(old=True), fail_close=outcome == "failure")
        blocked = AccountSender(account_record(old=True), block_close=True)
        pool._lanes[0]._sender = first
        pool._lanes[1]._sender = blocked
        operation = asyncio.create_task(
            client.import_session_string(export_session_string(account_record(old=False)), replace=True)
        )
        await blocked.close_started.wait()
        if outcome == "cancel":
            operation.cancel("first cancellation")
            await asyncio.sleep(0)
            operation.cancel("second cancellation")
        connecting = asyncio.create_task(client.connect())
        await asyncio.sleep(0)
        assert not operation.done()
        assert not connecting.done()
        assert not client.is_connected
        assert load_session_record(await storage.load(), 2) == account_record(old=True)
        blocked.close_release.set()
        if outcome == "cancel":
            with pytest.raises(asyncio.CancelledError, match="first cancellation"):
                await operation
        else:
            with pytest.raises(OSError, match="synthetic sender close failure"):
                await operation
        await connecting
        assert first.closed and blocked.closed
        assert load_session_record(await storage.load(), 2) == account_record(old=True)
        await client.disconnect()

    asyncio.run(scenario())


class CommitBlockedStorage(InMemorySessionStorage):
    def __init__(self, record: SessionRecord) -> None:
        super().__init__(record)
        self.committed = asyncio.Event()
        self.release = asyncio.Event()

    async def mutate(
        self, transform: Callable[[Mapping[str, Any] | None], SessionPayload | None]
    ) -> Mapping[str, Any] | None:
        result = await super().mutate(transform)
        self.committed.set()
        await self.release.wait()
        return result


def test_cancelled_committed_import_connects_only_after_cache_reconciliation() -> None:
    async def scenario() -> None:
        storage = CommitBlockedStorage(account_record(old=True))
        client = client_for(storage)
        old_sender = AccountSender(account_record(old=True))
        client._sender = old_sender
        built: list[AccountSender] = []

        def factory(record: SessionRecord) -> AccountSender:
            sender = AccountSender(record)
            built.append(sender)
            return sender

        client._sender_factory = factory
        operation = asyncio.create_task(
            client.import_session_string(export_session_string(account_record(old=False)), replace=True)
        )
        await storage.committed.wait()
        assert old_sender.closed
        operation.cancel("cancelled after commit")
        connecting = asyncio.create_task(client.connect())
        await asyncio.sleep(0)
        assert not operation.done()
        assert not connecting.done()
        assert not client.is_connected
        storage.release.set()
        with pytest.raises(asyncio.CancelledError, match="cancelled after commit"):
            await operation
        await connecting
        try:
            assert await download(client, "download") == b"bbb"
            assert [sender.key for sender in built] == [NEW_KEY]
        finally:
            await client.disconnect()

    asyncio.run(scenario())


def test_refused_implicit_replacement_keeps_existing_resources() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(account_record(old=True))
        client = client_for(storage)
        sender = AccountSender(account_record(old=True))
        client._sender = sender
        with pytest.raises(ValueError, match="not empty"):
            await client.import_session_string(export_session_string(account_record(old=False)))
        assert client._sender is sender
        assert not sender.closed
        assert load_session_record(await storage.load(), 2) == account_record(old=True)
        await client.disconnect()

    asyncio.run(scenario())


def test_terminal_disconnect_rejects_import_and_closes_old_media() -> None:
    async def scenario() -> None:
        client = client_for(InMemorySessionStorage(account_record(old=True)))
        senders: list[AccountSender] = []

        def factory(record: SessionRecord) -> AccountSender:
            sender = AccountSender(record)
            senders.append(sender)
            return sender

        client._sender_factory = factory
        await client.connect()
        assert await download(client, "download") == b"aaa"
        await client.disconnect()
        with pytest.raises(SessionStorageError, match="closed"):
            await client.import_session_string(export_session_string(account_record(old=False)), replace=True)
        assert all(sender.closed for sender in senders)
        assert not client.is_connected

    asyncio.run(scenario())


def test_failed_bootstrap_replacement_reloads_cursor_and_preserves_subscribers() -> None:
    class FailedBootstrapSender(AccountSender):
        async def request(
            self, body: object, *, content_related: bool = True, retry_safe: bool, request_timeout: float | None = None
        ) -> object:
            del body, content_related, retry_safe, request_timeout
            raise RuntimeError("synthetic bootstrap failure")

    async def scenario() -> None:
        source = account_record(old=True)
        source = replace(
            source,
            update_state=replace(source.update_state, pts=10),
            metadata={
                **source.metadata,
                "update_state_bootstrap_required": True,
                "updates": {"recent_update_keys": ["old-event"]},
            },
        )
        target = account_record(old=False)
        target = replace(
            target,
            update_state=replace(target.update_state, pts=300),
            metadata={**target.metadata, "updates": {"recent_update_keys": ["new-event"]}},
        )
        storage = InMemorySessionStorage(source)
        client = Client(ClientConfig(api_id=1, api_hash="synthetic", session_storage=storage))
        client._sender_factory = FailedBootstrapSender
        received: list[Update] = []
        client.on(Update, received.append)
        iterator = client.iter_updates()
        first = asyncio.create_task(anext(iterator))
        await asyncio.sleep(0)
        await client._emit_update(Update(raw="already-delivered"))
        assert (await first).raw == "already-delivered"
        with pytest.raises(RuntimeError, match="synthetic bootstrap failure"):
            await client.connect()
        manager = client._update_manager
        assert manager._cursor is not None and manager._cursor.pts == 10
        assert manager._duplicates.keys() == ("old-event",)
        await client._emit_update(Update(raw="old-queued"))
        await client._feed_raw_update(
            types.UpdateShortMessage(id=11, user_id=41, message="old", pts=11, pts_count=1, date=100)
        )
        public_queue = manager._updates
        raw_queue = manager._raw_updates
        assert not public_queue.empty() and not raw_queue.empty()

        await client.import_session_string(export_session_string(target), replace=True)

        assert client._update_manager is manager
        assert manager._updates is public_queue and manager._raw_updates is raw_queue
        assert public_queue.empty() and raw_queue.empty()
        assert manager._iterator_count == 1
        assert manager._duplicates.keys() == ()
        await client.connect()
        assert manager._cursor is not None and manager._cursor.pts == 300
        assert manager._duplicates.keys() == ("new-event",)
        pending = asyncio.create_task(anext(iterator))
        await client._feed_raw_update(
            types.UpdateShortMessage(id=42, user_id=93, message="new", pts=301, pts_count=1, date=200)
        )
        try:
            update = await asyncio.wait_for(pending, 1)
            assert isinstance(update, NewMessage)
            assert update.message is not None and update.message.id == 42
            assert received[-1] is update
            assert len(received) == 3
            assert load_session_record(await storage.load(), 2).update_state.pts == 301
        finally:
            await iterator.aclose()
            await client.disconnect()

    asyncio.run(scenario())


def test_history_iterator_paginates_raw_boundaries_and_stops_before_another_request(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    async def scenario() -> None:
        client = client_for(InMemorySessionStorage())
        peer = Peer(id=9, kind="user", access_hash=42)
        calls = []

        def page(*ids: int) -> types.MessagesMessagesSlice:
            messages = tuple(
                types.Message(id=i, peer_id=types.PeerUser(user_id=9), date=100, message=str(i))
                if i > 0
                else types.MessageEmpty(id=-i)
                for i in ids
            )
            return types.MessagesMessagesSlice(count=12, messages=messages, users=(), chats=(), topics=())

        results = iter((page(10, 9, -8), page(9, 7, 6), page(-5), page(4), page(4)))

        async def fetch(request: object, **_kwargs: object) -> object:
            assert isinstance(request, functions.MessagesGetHistory)
            calls.append((request.offset_id, request.offset_date, request.limit))
            return next(results)

        monkeypatch.setattr(client, "invoke", fetch)
        history = client.iter_history(peer, max_id=11, offset_date=1000, min_id=1, page_size=3)
        assert not calls
        assert (await anext(history)).id == 10
        assert calls == [(11, 1000, 3)]
        assert [message.id async for message in history] == [9, 7, 6, 4]
        assert calls == [(11, 1000, 3), (8, 0, 3), (6, 0, 3), (5, 0, 3), (4, 0, 3)]
        assert [msg async for msg in client.iter_history("@unused", limit=0)] == []
        with pytest.raises(ValueError, match="page_size"):
            await anext(client.iter_history(peer, page_size=101))
        results = iter((page(50, 49),))
        first = client.iter_history(peer, limit=2)
        assert (await anext(first)).id == 50
        await first.aclose()
        assert calls[-1] == (0, 0, 2)
        results = iter((page(47, 46),))
        assert [msg.id async for msg in client.iter_history(peer, limit=2)] == [47, 46]
        await client.disconnect()

    asyncio.run(scenario())


@pytest.mark.parametrize("spooled", [False, True])
def test_send_file_restores_only_missing_parts_and_reuses_the_original_request(
    monkeypatch: pytest.MonkeyPatch, spooled: bool
) -> None:
    async def scenario() -> None:
        client = client_for(InMemorySessionStorage())
        payload = bytes(range(251)) * 10
        parts: list[functions.UploadSaveFilePart] = []
        sends: list[functions.MessagesSendMedia] = []
        receipts: list[object] = []
        first_receipt = object()

        async def invoke(request: object, **kwargs: Any) -> object:
            if isinstance(request, functions.UploadSaveFilePart):
                parts.append(request)
                return True
            assert isinstance(request, functions.MessagesSendMedia)
            sends.append(request)
            if kwargs.get("quick_ack_callback") is not None:
                kwargs["quick_ack_callback"](first_receipt if len(sends) == 1 else object())
            if len(sends) <= 2:
                raise client_module.RpcError(f"FILE_PART_{3 - len(sends)}_MISSING", code=400)
            return types.UpdateShortSentMessage(id=101, pts=1, pts_count=1, date=1)

        monkeypatch.setattr(client, "invoke", invoke)
        async with client:
            message = await client.send_file(
                Peer(id=4, kind="user", access_hash=5),
                iter((payload[:700], payload[700:])) if spooled else payload,
                file_id=91,
                random_id=-112,
                part_size=1024,
                concurrency=1,
                media_lanes=0,
                quick_ack_callback=receipts.append,
            )
            assert client._media_schedulers.scheduler_count == 0
        assert message.id == 101
        assert [p.file_part for p in parts] == [0, 1, 2, 2, 1]
        assert [p.bytes for p in parts[3:]] == [payload[2048:], payload[1024:2048]]
        assert all(p.file_id == 91 for p in parts)
        assert len(sends) == 3 and sends[0] is sends[1] is sends[2]
        assert sends[0].random_id == -112 and sends[0].media.file.id == 91
        assert receipts == [first_receipt]

    event_loop.run(scenario())


@pytest.mark.parametrize(
    ("error", "options", "attempts"),
    [
        ("FILE_PART_0_MISSING", {}, 2),
        ("FILE_PART_4_MISSING", {}, 1),
        ("FILE_PART_0_MISSING", {"retry": False}, 1),
        ("FILE_PART_0_MISSING", {"max_retries": 0}, 1),
        ("FILE_PART_0_MISSING", {"streaming": True}, 1),
        ("FILE_PART_0_MISSING", {"thumb": types.InputFile(id=88, parts=1, name="thumb", md5_checksum="")}, 1),
        ("FILE_PART_0_INVALID", {}, 1),
    ],
)
def test_send_file_limits_repair_to_safe_single_uploads(
    monkeypatch: pytest.MonkeyPatch, error: str, options: dict[str, Any], attempts: int
) -> None:
    async def scenario() -> None:
        client = client_for(InMemorySessionStorage())
        calls = []

        async def invoke(request: object, **kwargs: Any) -> object:
            calls.append(request)
            if isinstance(request, functions.MessagesSendMedia):
                raise client_module.RpcError(error, code=400)
            assert isinstance(request, functions.UploadSaveFilePart | functions.UploadSaveBigFilePart)
            return True

        monkeypatch.setattr(client, "invoke", invoke)
        async with client:
            with pytest.raises(client_module.RpcError, match=error):
                await client.send_file(Peer(id=4, kind="user", access_hash=5), b"payload", media_lanes=0, **options)
            assert len(calls) == attempts * 2
            assert client._media_schedulers.scheduler_count == 0

    event_loop.run(scenario())


def _media_message_page(reference: bytes, *, protected_chat: bool = False) -> types.MessagesMessages:
    document = types.Document(
        id=72,
        access_hash=-34,
        file_reference=reference,
        date=10,
        dc_id=2,
        mime_type="text/plain",
        size=16,
        attributes=(),
    )
    peer = types.PeerChat(chat_id=9) if protected_chat else types.PeerUser(user_id=8)
    message = types.Message(
        id=7, peer_id=peer, date=10, media=types.MessageMediaDocument(document=document), message=""
    )
    chats = (
        (
            types.Chat(
                id=9,
                title="group",
                photo=types.ChatPhotoEmpty(),
                participants_count=3,
                date=10,
                version=1,
                noforwards=True,
            ),
        )
        if protected_chat
        else ()
    )
    return types.MessagesMessages(messages=(message,), chats=chats, users=(), topics=())


class _FileReplySender:
    is_connected = True
    connection_initialized = True

    def __init__(self, *responses: Any) -> None:
        self.requests: list[Any] = []
        self.responses = list(responses)

    async def request(self, body: object, **kwargs: Any) -> object:
        self.requests.append(body)
        if callback := kwargs.get("quick_ack_callback"):
            callback(client_module.QuickAckReceipt(token=len(self.requests), latency_ms=1, attempt=1))
        return self.responses.pop(0).serialize()

    async def disconnect(self) -> None:
        self.is_connected = False


def _raw_file_request(kind: str, reference: bytes) -> Any:
    target = types.InputDocument(id=72, access_hash=-34, file_reference=reference)
    first = types.InputMediaDocument(
        id=types.InputDocument(id=33, access_hash=41, file_reference=b"unchanged"),
        video_cover=types.InputPhoto(id=72, access_hash=-34, file_reference=b"cover"),
    )
    second = types.InputMediaDocument(id=target, spoiler=True)
    peer = types.InputPeerUser(user_id=8, access_hash=90)
    if kind == "album":
        return functions.MessagesSendMultiMedia(
            peer=peer,
            multi_media=(
                types.InputSingleMedia(media=first, random_id=1001, message="first"),
                types.InputSingleMedia(media=second, random_id=1002, message="second"),
            ),
        )
    if kind == "extended":
        media = types.InputMediaPaidMedia(stars_amount=10, extended_media=(first, second))
        return functions.MessagesSendMedia(peer=peer, media=media, message="two", random_id=1003)
    if kind == "rich":
        rich = types.InputRichMessageMarkdown(
            markdown="caption",
            files=(
                types.InputRichFileDocument(id="another", document=first.id),
                types.InputRichFileDocument(id="target", document=target),
            ),
        )
        return functions.MessagesSendMessage(peer=peer, rich_message=rich, message="", random_id=1004)
    if kind == "location":
        location = types.InputDocumentFileLocation(id=72, access_hash=-34, file_reference=reference, thumb_size="m")
        return functions.UploadGetFile(location=location, offset=4096, limit=4096)
    return functions.MessagesSaveGif(id=target, unsave=False)


@pytest.mark.parametrize(
    ("kind", "error"),
    [
        ("album", "FILE_REFERENCE_1_EXPIRED"),
        ("extended", "FILE_REFERENCE_1_INVALID"),
        ("rich", "FILE_REFERENCE_1_EMPTY"),
        ("location", "FILE_REFERENCE_INVALID"),
        ("single", "FILE_REFERENCE_EXPIRED"),
    ],
)
def test_raw_requests_renew_only_the_selected_attachment_after_a_server_rejection(kind: str, error: str) -> None:
    async def scenario() -> None:
        client = client_for(InMemorySessionStorage())
        original = _raw_file_request(kind, b"old")
        expected = _raw_file_request(kind, b"fresh")
        wire = original.serialize()
        answer = (
            types.BoolTrue()
            if kind == "single"
            else types.UploadFile(type=types.StorageFileUnknown(), mtime=1, bytes=b"part")
            if kind == "location"
            else types.Updates(updates=(), users=(), chats=(), seq=1, date=10)
        )
        sender = _FileReplySender(
            _media_message_page(b"old"), types.Error(code=400, text=error), _media_message_page(b"fresh"), answer
        )
        client._sender = sender
        receipts = []
        async with client:
            await client.get_history(Peer(id=8, kind="user", access_hash=90))
            result = await client.invoke(original, quick_ack_callback=receipts.append)
        assert result == (True if kind == "single" else answer)
        assert [receipt.token for receipt in receipts] == [2]
        _, sent, lookup, retried = sender.requests
        assert sent is original and original.serialize() == wire
        assert lookup == functions.MessagesGetMessages(id=(types.InputMessageID(id=7),))
        assert retried == expected and retried.serialize() == expected.serialize()
        if kind == "album":
            assert retried.multi_media[0] is original.multi_media[0]

    event_loop.run(scenario())


@pytest.mark.parametrize(
    "policy",
    [
        "out_of_range",
        "empty_item",
        "wrapped",
        "paid_stars",
        "paid_flood",
        "retry_off",
        "opt_out",
        "bad_error",
        "repeat",
        "no_budget",
    ],
)
def test_raw_reference_recovery_refuses_ambiguous_or_disabled_replays(policy: str) -> None:
    async def scenario() -> None:
        client = Client(
            ClientConfig(
                api_id=1,
                api_hash="synthetic",
                session_storage=InMemorySessionStorage(),
                max_request_retries=0 if policy == "no_budget" else 2,
            ),
            _updates_enabled=False,
        )
        request = _raw_file_request("album", b"old")
        if policy == "wrapped":
            request = functions.InvokeWithoutUpdates(query=request)
        elif policy == "paid_stars":
            request = replace(request, allow_paid_stars=5)
        elif policy == "paid_flood":
            request = replace(request, allow_paid_floodskip=True)
        elif policy == "empty_item":
            empty = replace(request.multi_media[0], media=types.InputMediaEmpty())
            request = replace(request, multi_media=(empty, request.multi_media[1]))
        error = {
            "out_of_range": "FILE_REFERENCE_2_INVALID",
            "empty_item": "FILE_REFERENCE_0_INVALID",
            "bad_error": "FILE_REFERENCE_%d_INVALID",
        }.get(policy, "FILE_REFERENCE_1_INVALID")
        refusal = types.Error(code=400, text=error)
        sender = _FileReplySender(_media_message_page(b"fresh"), refusal, refusal)
        client._sender = sender
        async with client:
            await client.get_history(Peer(id=8, kind="user", access_hash=90))
            with pytest.raises(client_module.RpcError) as caught:
                await client.invoke(
                    request, retry=False if policy == "retry_off" else None, refresh_file_references=policy != "opt_out"
                )
            assert caught.value.message == error
        assert sender.requests[1] is request
        assert len(sender.requests) == (3 if policy == "repeat" else 2)

    event_loop.run(scenario())


def test_distinct_album_rejections_renew_each_slot_without_restarting_previous_repairs() -> None:
    async def scenario() -> None:
        client = client_for(InMemorySessionStorage())
        album = _raw_file_request("album", b"second")
        first = replace(album.multi_media[0], media=_raw_file_request("album", b"first").multi_media[1].media)
        album = replace(album, multi_media=(first, album.multi_media[1]))
        sender = _FileReplySender(
            _media_message_page(b"fresh"),
            types.Error(code=400, text="FILE_REFERENCE_1_INVALID"),
            types.Error(code=400, text="FILE_REFERENCE_0_EXPIRED"),
            types.Updates(updates=(), users=(), chats=(), seq=1, date=10),
        )
        client._sender = sender
        receipts = []
        async with client:
            await client.get_history(Peer(id=8, kind="user", access_hash=90))
            await client.invoke(album, quick_ack_callback=receipts.append)
        assert [receipt.token for receipt in receipts] == [2]
        assert [
            tuple(item.media.id.file_reference for item in attempt.multi_media) for attempt in sender.requests[1:]
        ] == [(b"first", b"second"), (b"first", b"fresh"), (b"fresh", b"fresh")]
        for attempt in sender.requests[1:]:
            assert tuple(item.random_id for item in attempt.multi_media) == (1001, 1002)

    event_loop.run(scenario())


@pytest.mark.parametrize("kind", ["committed", "stale", "wrapped", "expired", "protected", "disabled", "rollback"])
def test_short_sent_replies_publish_only_accepted_plain_media_to_the_login_cache(
    kind: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    async def scenario() -> None:
        record = account_record(old=True)
        record = replace(record, update_state=replace(record.update_state, pts=1))
        storage = InMemorySessionStorage(record)
        client = Client(
            ClientConfig(api_id=1, api_hash="synthetic", session_storage=storage, auto_refresh_dc_options=False),
            _updates_enabled=kind != "disabled",
        )
        response = types.UpdateShortSentMessage(
            id=7,
            pts=1 if kind == "stale" else 2,
            pts_count=1,
            date=10,
            out=True,
            media=_media_message_page(b"fresh").messages[0].media,
            ttl_period=3600 if kind == "expired" else None,
        )
        sender = _FileReplySender(response, types.Error(code=400, text="FILE_REFERENCE_EXPIRED"), types.BoolTrue())
        client._sender = sender
        attempts = 0

        async def reject_write(generation: int) -> None:
            nonlocal attempts
            attempts += 1
            raise SessionStorageError("simulated commit failure")

        async with client:
            if kind == "rollback":
                monkeypatch.setattr(client._update_manager, "_persist_cursor", reject_write)
            send = functions.MessagesSendMessage(
                peer=types.InputPeerSelf(), message="text", random_id=1006, noforwards=kind == "protected"
            )
            assert (
                await client.invoke(functions.InvokeWithoutUpdates(query=send) if kind == "wrapped" else send)
                == response
            )
            operation = client.invoke(_raw_file_request("single", b"old"))
            if kind == "committed":
                assert await operation is True
                assert sender.requests[-1] == _raw_file_request("single", b"fresh")
            else:
                with pytest.raises(client_module.RpcError, match="FILE_REFERENCE_EXPIRED"):
                    await operation
                assert len(sender.requests) == 2
            assert attempts == int(kind == "rollback")

    event_loop.run(scenario())


@pytest.mark.parametrize("outcome", ["restore", "second_rejection", "retry_disabled", "paid_send", "different_login"])
def test_client_file_id_renews_a_rejected_single_attachment_once(outcome: str) -> None:
    async def scenario() -> None:
        client = client_for(InMemorySessionStorage())
        peer = Peer(id=8, kind="user", access_hash=90)
        sent: list[functions.MessagesSendMedia] = []
        refreshed = 0

        class Sender:
            is_connected = True
            connection_initialized = True

            async def request(self, request: object, **kwargs: Any) -> object:
                nonlocal refreshed
                if isinstance(request, functions.MessagesGetHistory):
                    return _media_message_page(b"expired")
                if isinstance(request, functions.MessagesGetMessages):
                    assert request.id == (types.InputMessageID(id=7),)
                    refreshed += 1
                    return _media_message_page(b"fresh")
                assert isinstance(request, functions.MessagesSendMedia)
                sent.append(request)
                if outcome == "different_login":
                    client._login_changed(signed_in=False)
                if len(sent) == 1 or outcome == "second_rejection":
                    return types.Error(code=400, text="FILE_REFERENCE_EXPIRED")
                return types.UpdateShortSentMessage(id=700, pts=1, pts_count=1, date=10)

            async def disconnect(self) -> None:
                self.is_connected = False

        client._sender = cast(Any, Sender())
        async with client:
            (message,) = await client.get_history(peer)
            assert message.media is not None and message.media.file_id is not None
            operation = client.send_file(
                peer,
                message.media.file_id,
                random_id=99,
                caption="attachment",
                spoiler=True,
                retry=False if outcome == "retry_disabled" else None,
                allow_paid_stars=3 if outcome == "paid_send" else None,
            )
            if outcome == "restore":
                assert (await operation).id == 700
            else:
                with pytest.raises(client_module.RpcError, match="FILE_REFERENCE_EXPIRED"):
                    await operation
        should_renew = outcome in ("restore", "second_rejection")
        assert refreshed == int(should_renew)
        assert [request.media.id.file_reference for request in sent] == (
            [b"expired", b"fresh"] if should_renew else [b"expired"]
        )
        for request in sent:
            assert request.random_id == 99 and request.message == "attachment"
            assert request.media.spoiler and request.media.id.id == 72 and request.media.id.access_hash == -34

    event_loop.run(scenario())


@pytest.mark.parametrize("source", ["history", "push"])
def test_conversation_protection_follows_normalized_media_across_history_and_updates(
    source: str, tmp_path: Path
) -> None:
    async def scenario() -> None:
        from miniproto import encode_file_id
        from miniproto.media import MediaDownloadError

        page = _media_message_page(b"temporary", protected_chat=True)
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=InMemorySessionStorage()))

        class Sender:
            is_connected = True
            connection_initialized = True

            async def request(self, request: object, **kwargs: Any) -> object:
                assert isinstance(request, functions.MessagesGetHistory)
                return page

            async def disconnect(self) -> None:
                self.is_connected = False

        client._sender = cast(Any, Sender())
        async with client:
            if source == "history":
                (message,) = await client.get_history(Peer(id=9, kind="chat"))
            else:
                seen: list[NewMessage] = []

                @client.on(NewMessage)
                async def collect(update: NewMessage) -> None:
                    seen.append(update)

                update = types.UpdateNewMessage(message=page.messages[0], pts=1, pts_count=1)
                await client._handle_raw_update(
                    types.Updates(updates=(update,), users=(), chats=page.chats, date=10, seq=1)
                )
                assert len(seen) == 1
                message = seen[0].message
            assert message is not None and message.media is not None
            assert message.media.protected and message.media.file_id is None
            with pytest.raises(ValueError, match="protected"):
                encode_file_id(message.media)
            target = tmp_path / "protected.bin"
            for value in (message, message.media, page.messages[0]):
                with pytest.raises(MediaDownloadError, match="protected"):
                    await client.download_media(value, target)
            assert not target.exists()

    event_loop.run(scenario())


def test_shared_media_budget_limits_auxiliaries_and_an_independent_client_without_coupling_shutdown() -> None:
    from miniproto import MediaBudget

    async def scenario() -> None:
        unit = 64 * 1024
        budget = MediaBudget(unit)
        account = replace(account_record(old=True), user=UserIdentity(id=55, is_bot=True))
        backend = InMemorySessionStorage(account)
        await backend.sibling("download-1").save(replace(account, auth_key=AuthKey(dc_id=2, key=b"b" * 256)))
        primary = Client(
            ClientConfig(api_id=1, api_hash="hash", session_storage=backend, media_budget=budget),
            _updates_enabled=False,
        )
        independent = Client(replace(primary.config, session_storage=InMemorySessionStorage()), _updates_enabled=False)
        async with primary, independent:
            (sibling,) = await primary._ensure_auxiliary_download_clients(2)
            assert sibling.config.media_budget is budget
            upload = primary._media_schedulers.open_transfer(dc_id=2, direction="upload", total_size=1)
            download = sibling._media_schedulers.open_transfer(dc_id=4, direction="download", total_size=1)
            other = independent._media_schedulers.open_transfer(dc_id=5, direction="download", total_size=1)
            first = await upload.acquire(1)
            try:
                second = asyncio.create_task(download.acquire(1))
                await asyncio.sleep(0)
                assert not second.done()
                assert budget.active_bytes == budget.queued_bytes == unit
                third = asyncio.create_task(other.acquire(1))
                await asyncio.sleep(0)
                assert budget.queued_bytes == 2 * unit and not third.done()
                await independent.disconnect()
                with pytest.raises(asyncio.CancelledError):
                    await third
                assert budget.active_bytes == budget.queued_bytes == unit
            finally:
                first.release()
            async with await asyncio.wait_for(second, timeout=1):
                assert budget.active_bytes == unit and not budget.queued_bytes
            await download.close()
            await upload.close()
            await other.close()
        assert budget.active_bytes == budget.queued_bytes == 0

    event_loop.run(scenario())


def test_single_part_media_reuses_warm_lane_without_opening_idle_sessions() -> None:
    async def scenario() -> None:
        client = client_for(InMemorySessionStorage(account_record(old=False)))
        opened = []

        class Sender:
            is_connected = True
            connection_initialized = True

            async def request(self, request: object, **kwargs: Any) -> object:
                if isinstance(request, functions.UploadSaveFilePart):
                    return True
                assert isinstance(request, functions.MessagesSendMedia)
                return types.UpdateShortSentMessage(id=5, pts=1, pts_count=1, date=1)

            async def disconnect(self) -> None:
                self.is_connected = False

        def build(record: SessionRecord) -> RawSender:
            opened.append(record.dc_id)
            return cast(RawSender, Sender())

        client._sender = cast(RawSender, Sender())
        client._sender_factory = build
        async with client:
            for _ in range(3):
                await client.send_file(Peer(id=15, kind="user", access_hash=21), b"a" * 1024, media_lanes=8)
            assert opened == [2]
            with pytest.raises(ValueError, match="empty"):
                await client.send_file(Peer(id=15, kind="user", access_hash=21), b"", media_lanes=8)
            assert opened == [2]

    event_loop.run(scenario())


@pytest.mark.parametrize(
    ("size", "requests", "pending", "connections"),
    [(4096, 4, 8, 1), (4096, 5, 8, 2), (4096, 2, 1, 2), (64 * 1024, 2, 8, 2)],
)
def test_single_part_bursts_share_a_warm_connection_until_load_or_capacity_requires_another(
    size: int, requests: int, pending: int, connections: int
) -> None:
    from miniproto.media.lanes import _MediaInvokeContext

    async def scenario() -> None:
        storage = InMemorySessionStorage(account_record(old=False))
        client = Client(
            ClientConfig(api_id=1, api_hash="hash", session_storage=storage, max_pending_rpcs=pending),
            _updates_enabled=False,
        )
        started = asyncio.Event()
        release = asyncio.Event()
        sent: list[list[int]] = []

        class Sender:
            is_connected = True
            connection_initialized = True

            def __init__(self, record: SessionRecord) -> None:
                self.ids: list[int] = []
                sent.append(self.ids)

            async def request(self, body: object, **kwargs: Any) -> object:
                assert isinstance(body, functions.UploadSaveFilePart)
                if body.file_id:
                    self.ids.append(body.file_id)
                    if sum(map(len, sent)) == requests:
                        started.set()
                    await release.wait()
                return True

            async def disconnect(self) -> None:
                self.is_connected = False

        async def send(file_id: int) -> None:
            async with _MediaInvokeContext(client, 2, kind="upload", total_size=size) as media:
                assert await media(functions.UploadSaveFilePart(file_id=file_id, file_part=0, bytes=bytes(size)))

        client._sender_factory = Sender
        async with client:
            await send(0)
            burst = asyncio.gather(*(send(index + 1) for index in range(requests)))
            try:
                await asyncio.wait_for(started.wait(), timeout=1)
                assert len(sent) == connections
                assert all(0 < len(ids) <= pending for ids in sent)
                assert sorted(index for ids in sent for index in ids) == list(range(1, requests + 1))
            finally:
                release.set()
                await burst

    event_loop.run(scenario())


@pytest.mark.parametrize("stage", ["build", "connect"])
def test_tiny_transfers_pass_a_stalled_lane_and_cancellation_returns_its_budget(stage: str) -> None:
    from miniproto import MediaBudget
    from miniproto.media.lanes import _MediaInvokeContext

    async def scenario() -> None:
        size = 512 * 1024
        budget = MediaBudget((1 if stage == "build" else 2) * size + 64 * 1024)
        config = ClientConfig(api_id=1, api_hash="hash", session_storage=InMemorySessionStorage(account_record(old=False)), media_budget=budget)  # fmt: skip
        client = Client(config, _updates_enabled=False)
        first_started = asyncio.Event()
        stalled = asyncio.Event()
        release = asyncio.Event()
        opened = 0
        probes: list[int] = []

        class Sender:
            connection_initialized = True
            is_usable = True

            def __init__(self, connected: bool) -> None:
                self.is_connected = connected

            async def request(self, body: object, **kwargs: Any) -> object:
                assert isinstance(body, functions.UploadSaveFilePart)
                if not self.is_connected:
                    stalled.set()
                    await release.wait()
                elif not body.file_id:
                    first_started.set()
                    await release.wait()
                else:
                    assert budget.active_bytes == budget.max_bytes
                    probes.append(body.file_id)
                    await asyncio.sleep(0)
                return True

            async def disconnect(self) -> None:
                self.is_connected = False

        async def build(record: SessionRecord) -> Sender:
            nonlocal opened
            opened += 1
            if opened == 2 and stage == "build":
                stalled.set()
                await release.wait()
            return Sender(opened == 1)

        async def probe(index: int) -> None:
            async with _MediaInvokeContext(client, 2, kind="upload", total_size=4096) as media:
                assert await media(functions.UploadSaveFilePart(file_id=index, file_part=0, bytes=bytes(4096)))

        client._sender_factory = build
        async with client, _MediaInvokeContext(client, 2, kind="upload", total_size=2 * size) as bulk:
            first = asyncio.create_task(bulk(functions.UploadSaveFilePart(file_id=0, file_part=0, bytes=bytes(size))))
            second = asyncio.create_task(bulk(functions.UploadSaveFilePart(file_id=0, file_part=1, bytes=bytes(size))))
            try:
                async with asyncio.timeout(1):
                    await first_started.wait()
                    await stalled.wait()
                    await asyncio.gather(*(probe(index) for index in range(1, 9)))
                assert sorted(probes) == list(range(1, 9))
                assert opened == 2 and not first.done() and not second.done()
            finally:
                second.cancel()
                release.set()
                await first
                with pytest.raises(asyncio.CancelledError):
                    await second
            assert budget.active_bytes == budget.queued_bytes == 0
        assert client._media_schedulers.scheduler_count == 0

    event_loop.run(scenario())
