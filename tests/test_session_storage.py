from __future__ import annotations

import asyncio
import base64
import hashlib
import hmac
import json
import os
import sqlite3
import threading
from contextlib import closing
from dataclasses import replace
from datetime import UTC, datetime
from typing import Any, cast

import pytest

from miniproto import (
    AuthKey,
    DCOption,
    EncryptedSQLiteSessionStorage,
    InMemorySessionStorage,
    PeerCacheEntry,
    SessionRecord,
    UpdateState,
    UserIdentity,
    event_loop,
)
from miniproto.client import _CachedSessionStorage
from miniproto.errors import SessionEnvelopeError, SessionStorageError
from miniproto.session.models import session_record_from_mapping
from miniproto.session.storage import deserialize_session_data, serialize_session_data


def run(coro):
    return event_loop.run(coro)


def archived_envelope(plaintext: bytes, *, version: int = 1, domain: str | None = None) -> bytes:
    """Write an archive using the historical format independently of the current storage backend."""
    keys = hashlib.pbkdf2_hmac("sha256", b"a" * 32, b"miniproto-session-storage-v1", 200_000, dklen=64)
    nonce = bytes(range(32))
    stream = b"".join(
        hmac.digest(keys[:32], nonce + i.to_bytes(8, "big"), "sha256") for i in range((len(plaintext) + 31) // 32)
    )
    ciphertext = bytes(a ^ b for a, b in zip(plaintext, stream[: len(plaintext)], strict=True))
    header = b"miniproto-session-envelope-v1\0" + version.to_bytes(2, "big")
    envelope = {"version": version, "cipher": "hmac-sha256-ctr", "kdf": "pbkdf2-hmac-sha256", "mac": "hmac-sha256"}
    if version == 2:
        assert domain is not None
        encoded = domain.encode()
        header += len(encoded).to_bytes(2, "big") + encoded
        envelope["domain"] = domain
    for field, value in (
        ("nonce", nonce),
        ("payload", ciphertext),
        ("tag", hmac.digest(keys[32:], header + nonce + ciphertext, "sha256")),
    ):
        envelope[field] = base64.b64encode(value).decode()
    return json.dumps(envelope).encode()


def sample_record() -> SessionRecord:
    return SessionRecord(
        dc_id=2,
        auth_key=AuthKey(dc_id=2, key=b"auth-key-bytes", key_id=123),
        dc_options=(DCOption(id=2, ip_address="149.154.167.51", port=443),),
        user=UserIdentity(id=42, access_hash=99, username="alice", phone="+12025550123"),
        update_state=UpdateState(pts=10, qts=3, seq=7, date=datetime(2026, 6, 30, tzinfo=UTC)),
        peers=(PeerCacheEntry(id=42, kind="user", access_hash=99, username="alice"),),
        metadata={"layer": 201, "note": "kept"},
    )


class PausingSQLiteStorage(EncryptedSQLiteSessionStorage):
    def __init__(self, path) -> None:
        super().__init__(path, key="a" * 32)
        self.paused_operation: str | None = None
        self.operation_started = threading.Event()
        self.operation_release = threading.Event()
        self.operation_failure: BaseException | None = None

    def pause(self, operation: str, *, failure: BaseException | None = None) -> None:
        self.paused_operation = operation
        self.operation_failure = failure
        self.operation_started.clear()
        self.operation_release.clear()

    def _wait_if_paused(self, operation: str) -> None:
        if self.paused_operation != operation:
            return
        self.operation_started.set()
        assert self.operation_release.wait(timeout=2)
        if self.operation_failure is not None:
            raise self.operation_failure

    def _save_sync(self, data) -> None:
        self._wait_if_paused("save")
        super()._save_sync(data)

    def _mutate_sync(self, transform, *, preserve_peers=False, projection=None):
        self._wait_if_paused("mutate")
        return super()._mutate_sync(transform, preserve_peers=preserve_peers, projection=projection)

    def _clear_sync(self) -> None:
        self._wait_if_paused("clear")
        super()._clear_sync()

    def _close_sync(self) -> None:
        self._wait_if_paused("close")
        super()._close_sync()


def test_in_memory_storage_preserves_mapping_payloads_and_copies() -> None:
    async def scenario() -> None:
        initial = {"auth_key": b"secret", "nested": {"created_at": datetime(2026, 6, 30, tzinfo=UTC)}}
        storage = InMemorySessionStorage(initial)
        loaded = await storage.load()
        assert loaded is not None
        assert loaded == initial
        assert loaded is not initial
        assert loaded["nested"] is not initial["nested"]
        await storage.save({"auth_key": b"new-secret"})
        assert await storage.load() == {"auth_key": b"new-secret"}
        await storage.clear()
        assert await storage.load() is None
        await storage.close()

    run(scenario())


def test_in_memory_mutate_is_atomic_isolated_and_tracks_changed_domains() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(sample_record())
        received: dict[str, object] = {}

        def transform(payload):
            assert payload is not None
            received["payload"] = payload
            record = session_record_from_mapping(payload)
            return replace(record, peers=(*record.peers, PeerCacheEntry(id=99, kind="channel", access_hash=999)))

        committed = await storage.mutate(transform)
        assert committed is not None
        assert committed is not received["payload"]
        assert session_record_from_mapping(committed).peers[-1].id == 99
        assert storage.domain_revisions() == {"auth": 0, "peers": 1, "update_state": 0, "metadata": 0, "payload": 0}

        mutable = cast(dict[str, Any], committed)
        mutable["dc_id"] = 5
        mutable["metadata"]["note"] = "caller edit"
        loaded = await storage.load()
        assert loaded is not None
        assert loaded["dc_id"] == 2
        assert loaded["metadata"]["note"] == "kept"

    run(scenario())


def test_in_memory_mutate_failure_and_unchanged_save_do_not_advance_revisions() -> None:
    async def scenario() -> None:
        initial = sample_record()
        storage = InMemorySessionStorage(initial)
        before = await storage.load()

        def fail(_payload):
            raise RuntimeError("transform failed")

        with pytest.raises(RuntimeError, match="transform failed"):
            await storage.mutate(fail)
        assert await storage.load() == before
        assert storage.domain_revisions() == {"auth": 0, "peers": 0, "update_state": 0, "metadata": 0, "payload": 0}
        assert before is not None
        await storage.save(initial)
        assert all(revision == 0 for revision in storage.domain_revisions().values())

    run(scenario())


def test_in_memory_close_is_idempotent_and_rejects_later_operations() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(sample_record())
        await storage.close()
        await storage.close()
        with pytest.raises(SessionStorageError, match="closed"):
            await storage.load()
        with pytest.raises(SessionStorageError, match="closed"):
            await storage.save(sample_record())
        with pytest.raises(SessionStorageError, match="closed"):
            await storage.mutate(lambda payload: payload)
        with pytest.raises(SessionStorageError, match="closed"):
            await storage.clear()

    run(scenario())


def test_in_memory_mutate_rejects_async_transform_without_changing_state() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage({"value": 1})

        async def async_transform(payload):
            return payload

        with pytest.raises(TypeError, match="synchronous"):
            await storage.mutate(cast(Any, async_transform))
        assert await storage.load() == {"value": 1}
        assert all(revision == 0 for revision in storage.domain_revisions().values())

    run(scenario())


def test_in_memory_storage_reuses_named_siblings() -> None:
    storage = InMemorySessionStorage()
    first = storage.sibling("download-1")
    assert first is storage.sibling("download-1")
    assert first is not storage.sibling("download-2")


def test_session_record_serialization_round_trips_dataclass_payload() -> None:
    record = sample_record()
    decoded = deserialize_session_data(serialize_session_data(record))
    restored = session_record_from_mapping(decoded)
    assert restored == record


def test_encrypted_sqlite_storage_requires_key(tmp_path) -> None:
    with pytest.raises(ValueError, match="requires a key"):
        EncryptedSQLiteSessionStorage(tmp_path / "session.sqlite")


def test_encrypted_sqlite_storage_load_save_clear_close(tmp_path) -> None:
    async def scenario() -> None:
        storage = EncryptedSQLiteSessionStorage(tmp_path / "session.sqlite", key="x" * 32)
        assert await storage.load() is None
        expected = sample_record()
        await storage.save(expected)
        loaded = await storage.load()
        assert loaded is not None
        assert loaded["auth_key"]["key"] == b"auth-key-bytes"
        assert loaded["update_state"]["pts"] == 10
        assert session_record_from_mapping(loaded) == expected
        await storage.clear()
        assert await storage.load() is None
        await storage.close()

    run(scenario())


def test_encrypted_sqlite_storage_uses_stable_sibling_paths_and_keys(tmp_path) -> None:
    async def scenario() -> None:
        storage = EncryptedSQLiteSessionStorage(tmp_path / "bot.sqlite", key="x" * 32)
        sibling = storage.sibling("download-1")
        assert sibling.path == tmp_path / "bot-download-1.sqlite"
        await sibling.save({"auth_key": b"auxiliary"})
        reopened = storage.sibling("download-1")
        assert reopened.path == sibling.path
        assert await reopened.load() == {"auth_key": b"auxiliary"}

    run(scenario())


@pytest.mark.parametrize("name", ["", ".", "../other", "download/1", "download\\1"])
def test_session_storage_rejects_unsafe_sibling_names(name) -> None:
    with pytest.raises(ValueError, match="sibling name"):
        InMemorySessionStorage().sibling(name)


def test_encrypted_sqlite_storage_splits_encrypted_rows_by_session_domain(tmp_path) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key="x" * 32)
        expected = sample_record()
        await storage.save(expected)
        with sqlite3.connect(path) as connection:
            rows = connection.execute("SELECT domain, envelope FROM session_domains ORDER BY domain").fetchall()
        assert [row[0] for row in rows] == ["auth", "metadata", "peers", "update_state"]
        assert all(b"auth-key-bytes" not in row[1] and b"alice" not in row[1] for row in rows)
        loaded = await storage.load()
        assert loaded is not None
        assert session_record_from_mapping(loaded) == expected
        await storage.clear()
        with sqlite3.connect(path) as connection:
            count = connection.execute("SELECT count(*) FROM session_domains").fetchone()[0]
        assert count == 0

    run(scenario())


def test_encrypted_sqlite_storage_uses_environment_key(tmp_path, monkeypatch) -> None:
    async def scenario() -> None:
        monkeypatch.setenv("MINIPROTO_SESSION_KEY", "env-key-material-that-is-long-enough")
        storage = EncryptedSQLiteSessionStorage(tmp_path / "session.sqlite")
        await storage.save({"auth_key": b"from-env"})
        assert await storage.load() == {"auth_key": b"from-env"}

    run(scenario())


def test_encrypted_sqlite_storage_rejects_wrong_key(tmp_path) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key="a" * 32)
        await storage.save({"auth_key": b"secret"})
        wrong = EncryptedSQLiteSessionStorage(path, key="b" * 32)
        with pytest.raises(SessionEnvelopeError, match="authentication failed"):
            await wrong.load()

    run(scenario())


def test_encrypted_sqlite_storage_rejects_corrupted_envelope(tmp_path) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key="a" * 32)
        await storage.save({"auth_key": b"secret"})
        with sqlite3.connect(path) as connection:
            connection.execute("UPDATE session_domains SET envelope = ? WHERE domain = ?", (b"not-json", "payload"))
        with pytest.raises(SessionEnvelopeError, match="header"):
            await storage.load()

    run(scenario())


def test_encrypted_sqlite_storage_binds_envelopes_to_their_domain(tmp_path) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key="a" * 32)
        await storage.save(sample_record())
        with sqlite3.connect(path) as connection:
            auth = connection.execute("SELECT envelope FROM session_domains WHERE domain = 'auth'").fetchone()[0]
            peers = connection.execute("SELECT envelope FROM session_domains WHERE domain = 'peers'").fetchone()[0]
            connection.execute("UPDATE session_domains SET envelope = ? WHERE domain = 'auth'", (peers,))
            connection.execute("UPDATE session_domains SET envelope = ? WHERE domain = 'peers'", (auth,))

        with pytest.raises(SessionEnvelopeError, match=r"domain|authentication"):
            await storage.load()

    run(scenario())


@pytest.mark.skipif(os.name == "nt", reason="POSIX permission bits are not enforced on Windows")
def test_encrypted_sqlite_storage_creates_private_database_file(tmp_path) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key="a" * 32)
        await storage.save(sample_record())
        assert path.stat().st_mode & 0o777 == 0o600

    run(scenario())


def test_encrypted_sqlite_storage_atomic_overwrite(tmp_path) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key="a" * 32)
        await storage.save({"auth_key": b"old", "dc_id": 1})
        await storage.save({"auth_key": b"new", "dc_id": 2})
        assert await storage.load() == {"auth_key": b"new", "dc_id": 2}
        with sqlite3.connect(path) as connection:
            count = connection.execute(
                "SELECT count(*) FROM session_domains WHERE domain = ?", ("payload",)
            ).fetchone()[0]
        assert count == 1

    run(scenario())


def test_encrypted_sqlite_mutate_rewrites_only_changed_domains(tmp_path) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key="a" * 32)
        await storage.save(sample_record())
        with sqlite3.connect(path) as connection:
            before = dict(connection.execute("SELECT domain, envelope FROM session_domains").fetchall())
        revisions_before = dict(storage.domain_revisions())

        def add_peer(payload):
            assert payload is not None
            record = session_record_from_mapping(payload)
            return replace(record, peers=(*record.peers, PeerCacheEntry(id=100, kind="user", access_hash=1000)))

        committed = await storage.mutate(add_peer)
        assert committed is not None
        with sqlite3.connect(path) as connection:
            after = dict(connection.execute("SELECT domain, envelope FROM session_domains").fetchall())
        assert after["peers"] != before["peers"]
        assert after["auth"] == before["auth"]
        assert after["update_state"] == before["update_state"]
        assert after["metadata"] == before["metadata"]
        assert storage.domain_revisions() == {**revisions_before, "peers": revisions_before["peers"] + 1}

    run(scenario())


@pytest.mark.parametrize("backend", ["memory", "sqlite"])
def test_cursor_commit_preserves_peer_corrections_and_snapshot_isolation(backend, tmp_path) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        store = InMemorySessionStorage() if backend == "memory" else EncryptedSQLiteSessionStorage(path, key="a" * 32)
        writer = store if backend == "memory" else EncryptedSQLiteSessionStorage(path, key="a" * 32)
        cache = _CachedSessionStorage(store)
        original = sample_record()
        await cache.save(original)
        newer = replace(original, peers=(PeerCacheEntry(id=42, kind="user", access_hash=333, username="new"),))
        await writer.save(newer)
        if backend == "sqlite":
            with closing(sqlite3.connect(path)) as db:
                before = dict(db.execute("SELECT domain, envelope FROM session_domains"))

        def persist(payload):
            return replace(session_record_from_mapping(payload), update_state=UpdateState(pts=11))

        await cache._commit_update(persist, preserve_peers=True)
        first = await cache.load()
        assert first and first["peers"][0]["access_hash"] == 333
        first["peers"][0]["access_hash"] = 444
        for storage in (cache, writer):
            record = session_record_from_mapping(await storage.load() or {})
            assert record.update_state.pts == 11
            assert record.peers == newer.peers
            assert record.metadata == original.metadata
            assert record.auth_key == original.auth_key
        if backend == "sqlite":
            with closing(sqlite3.connect(path)) as db:
                after = dict(db.execute("SELECT domain, envelope FROM session_domains"))
            assert {name for name in after if after[name] != before[name]} == {"update_state"}
            await writer.close()
        await cache.close()

    run(scenario())


def test_cursor_commit_rejects_an_unauthenticated_peer_domain(tmp_path) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        cache = _CachedSessionStorage(EncryptedSQLiteSessionStorage(path, key="a" * 32))
        original = sample_record()
        await cache.save(original)
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("UPDATE session_domains SET envelope=? WHERE domain='peers'", (b"damaged",))
        with pytest.raises(SessionEnvelopeError):
            await cache._commit_update(lambda _: SessionRecord(update_state=UpdateState(pts=11)), preserve_peers=True)
        assert session_record_from_mapping(await cache.load() or {}) == original
        await cache.close()

    run(scenario())


def test_encrypted_sqlite_mutate_rolls_back_all_domains_when_encryption_fails(tmp_path, monkeypatch) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key="a" * 32)
        await storage.save(sample_record())
        with sqlite3.connect(path) as connection:
            before = dict(connection.execute("SELECT domain, envelope FROM session_domains").fetchall())
        revisions_before = dict(storage.domain_revisions())
        encrypt = storage._encrypt
        calls = 0

        def fail_second_encryption(plaintext: bytes, *, domain: str) -> bytes:
            nonlocal calls
            calls += 1
            if calls == 2:
                raise RuntimeError("encryption failed")
            return encrypt(plaintext, domain=domain)

        monkeypatch.setattr(storage, "_encrypt", fail_second_encryption)

        def change_two_domains(payload):
            assert payload is not None
            record = session_record_from_mapping(payload)
            metadata = dict(record.metadata)
            metadata["changed"] = True
            return replace(
                record, peers=(*record.peers, PeerCacheEntry(id=100, kind="user", access_hash=1000)), metadata=metadata
            )

        with pytest.raises(RuntimeError, match="encryption failed"):
            await storage.mutate(change_two_domains)
        with sqlite3.connect(path) as connection:
            after = dict(connection.execute("SELECT domain, envelope FROM session_domains").fetchall())
        assert after == before
        assert storage.domain_revisions() == revisions_before

    run(scenario())


def test_encrypted_sqlite_mutate_migrates_legacy_envelope(tmp_path) -> None:
    async def scenario() -> None:
        path = tmp_path / "legacy.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key="a" * 32)
        record = sample_record()
        path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(path) as connection:
            connection.execute(
                """
                CREATE TABLE session_records (
                    name TEXT PRIMARY KEY,
                    envelope BLOB NOT NULL,
                    updated_at TEXT NOT NULL
                )
                """
            )
            connection.execute(
                "INSERT INTO session_records (name, envelope, updated_at) VALUES (?, ?, ?)",
                ("default", archived_envelope(serialize_session_data(record)), datetime.now(UTC).isoformat()),
            )

        committed = await storage.mutate(
            lambda payload: replace(
                session_record_from_mapping(payload or {}),
                peers=(PeerCacheEntry(id=100, kind="user", access_hash=1000),),
            )
        )
        assert committed is not None
        with sqlite3.connect(path) as connection:
            legacy_count = connection.execute("SELECT count(*) FROM session_records").fetchone()[0]
            domains = {row[0] for row in connection.execute("SELECT domain FROM session_domains").fetchall()}
        assert legacy_count == 0
        assert domains == {"auth", "peers", "update_state", "metadata"}
        assert session_record_from_mapping(committed).auth_key == record.auth_key
        assert storage.domain_revisions() == {"auth": 0, "peers": 1, "update_state": 0, "metadata": 0, "payload": 0}

    run(scenario())


def test_encrypted_sqlite_mutate_rolls_back_when_second_domain_write_fails(tmp_path) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key="a" * 32)
        await storage.save(sample_record())
        with sqlite3.connect(path) as connection:
            before = dict(connection.execute("SELECT domain, envelope FROM session_domains").fetchall())
            connection.execute(
                """
                CREATE TRIGGER fail_metadata_update
                BEFORE UPDATE ON session_domains
                WHEN NEW.domain = 'metadata'
                BEGIN
                    SELECT RAISE(FAIL, 'metadata write failed');
                END
                """
            )
        revisions_before = dict(storage.domain_revisions())

        def change_two_domains(payload):
            assert payload is not None
            record = session_record_from_mapping(payload)
            metadata = dict(record.metadata)
            metadata["changed"] = True
            return replace(
                record, peers=(*record.peers, PeerCacheEntry(id=100, kind="user", access_hash=1000)), metadata=metadata
            )

        with pytest.raises(SessionStorageError, match="mutate"):
            await storage.mutate(change_two_domains)
        with sqlite3.connect(path) as connection:
            after = dict(connection.execute("SELECT domain, envelope FROM session_domains").fetchall())
        assert after == before
        assert storage.domain_revisions() == revisions_before

    run(scenario())


def test_encrypted_sqlite_close_is_idempotent_and_rejects_later_operations(tmp_path) -> None:
    async def scenario() -> None:
        storage = EncryptedSQLiteSessionStorage(tmp_path / "session.sqlite", key="a" * 32)
        await storage.close()
        await storage.close()
        with pytest.raises(SessionStorageError, match="closed"):
            await storage.load()
        with pytest.raises(SessionStorageError, match="closed"):
            await storage.save(sample_record())
        with pytest.raises(SessionStorageError, match="closed"):
            await storage.mutate(lambda payload: payload)
        with pytest.raises(SessionStorageError, match="closed"):
            await storage.clear()

    run(scenario())


@pytest.mark.parametrize("backend", ["memory", "sqlite"])
def test_atomic_mutations_preserve_concurrent_auth_peer_update_and_metadata_changes(backend, tmp_path) -> None:
    async def scenario() -> None:
        initial = sample_record()
        storage = (
            InMemorySessionStorage(initial)
            if backend == "memory"
            else EncryptedSQLiteSessionStorage(tmp_path / "session.sqlite", key="a" * 32)
        )
        if backend == "sqlite":
            await storage.save(initial)

        def add_peer(payload):
            assert payload is not None
            record = session_record_from_mapping(payload)
            return replace(record, peers=(*record.peers, PeerCacheEntry(id=100, kind="channel", access_hash=1000)))

        def advance_cursor(payload):
            assert payload is not None
            return replace(
                session_record_from_mapping(payload),
                update_state=UpdateState(pts=20, qts=4, seq=8, date=datetime(2026, 7, 1, tzinfo=UTC)),
            )

        def persist_salt(payload):
            assert payload is not None
            record = session_record_from_mapping(payload)
            metadata = dict(record.metadata)
            metadata["server_salt"] = 456
            return replace(record, metadata=metadata)

        def persist_dc_auth(payload):
            assert payload is not None
            record = session_record_from_mapping(payload)
            metadata = dict(record.metadata)
            metadata["dc_auth"] = {"4": {"key": b"m" * 32, "salt": 789}}
            return replace(record, metadata=metadata)

        await asyncio.gather(
            storage.mutate(add_peer),
            storage.mutate(advance_cursor),
            storage.mutate(persist_salt),
            storage.mutate(persist_dc_auth),
        )
        await asyncio.gather(
            storage.mutate(
                lambda payload: replace(session_record_from_mapping(payload or {}), auth_key=None, user=None)
            ),
            storage.mutate(add_peer),
        )
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.auth_key is None
        assert record.user is None
        assert record.update_state.pts == 20
        assert record.metadata["server_salt"] == 456
        assert record.metadata["dc_auth"]["4"]["salt"] == 789
        assert {peer.id for peer in record.peers} >= {42, 100}

    run(scenario())


def test_sqlite_mutation_queued_after_clear_receives_none(tmp_path) -> None:
    class PausingClearStorage(EncryptedSQLiteSessionStorage):
        def __init__(self, path) -> None:
            super().__init__(path, key="a" * 32)
            self.clear_acquired = threading.Event()
            self.clear_release = threading.Event()

        def _clear_sync(self) -> None:
            with self._lock:
                self.clear_acquired.set()
                assert self.clear_release.wait(timeout=2)
                super()._clear_sync()

    async def scenario() -> None:
        storage = PausingClearStorage(tmp_path / "session.sqlite")
        await storage.save(sample_record())
        clear_task = asyncio.create_task(storage.clear())
        assert await asyncio.to_thread(storage.clear_acquired.wait, 2)
        received = []
        mutation_task = asyncio.create_task(storage.mutate(lambda payload: received.append(payload) or payload))
        await asyncio.sleep(0)
        storage.clear_release.set()
        await clear_task
        assert await mutation_task is None
        assert received == [None]

    run(scenario())


def test_sqlite_close_commits_active_mutation_then_rejects_queued_mutation(tmp_path) -> None:
    class PausingCloseStorage(EncryptedSQLiteSessionStorage):
        def __init__(self, path) -> None:
            super().__init__(path, key="a" * 32)
            self.close_acquired = threading.Event()
            self.close_release = threading.Event()

        def _close_sync(self) -> None:
            with self._lock:
                self.close_acquired.set()
                assert self.close_release.wait(timeout=2)
                super()._close_sync()

    async def scenario() -> None:
        storage = PausingCloseStorage(tmp_path / "session.sqlite")
        await storage.save(sample_record())
        mutation_started = threading.Event()
        mutation_release = threading.Event()

        def active_mutation(payload):
            mutation_started.set()
            assert mutation_release.wait(timeout=2)
            assert payload is not None
            record = session_record_from_mapping(payload)
            metadata = dict(record.metadata)
            metadata["active_committed"] = True
            return replace(record, metadata=metadata)

        active_task = asyncio.create_task(storage.mutate(active_mutation))
        assert await asyncio.to_thread(mutation_started.wait, 2)
        close_task = asyncio.create_task(storage.close())
        await asyncio.sleep(0)
        mutation_release.set()
        committed = await active_task
        assert committed is not None
        assert committed["metadata"]["active_committed"] is True
        assert await asyncio.to_thread(storage.close_acquired.wait, 2)
        mutation_task = asyncio.create_task(storage.mutate(lambda payload: payload))
        await asyncio.sleep(0)
        storage.close_release.set()
        await close_task
        with pytest.raises(SessionStorageError, match="closed"):
            await mutation_task

    run(scenario())


@pytest.mark.parametrize("backend", ["memory", "sqlite"])
def test_record_snapshot_save_and_mutation_preserve_domain_layout(backend, tmp_path):
    async def scenario():
        path = tmp_path / "session.sqlite"
        storage = InMemorySessionStorage() if backend == "memory" else EncryptedSQLiteSessionStorage(path, key="a" * 32)
        await storage.save(sample_record())
        snapshot = await storage.load()
        assert snapshot is not None
        revisions = dict(storage.domain_revisions())

        def ciphertexts():
            with closing(sqlite3.connect(path)) as db:
                return dict(db.execute("SELECT domain, envelope FROM session_domains"))

        before = ciphertexts() if backend == "sqlite" else {}
        await storage.save(dict(snapshot))
        assert await storage.mutate(lambda current: current) == snapshot
        assert storage.domain_revisions() == revisions
        if backend == "sqlite":
            assert ciphertexts() == before

        def edit_metadata(current):
            current["metadata"]["note"] = "updated"
            return current

        await storage.mutate(edit_metadata)
        assert storage.domain_revisions() == {**revisions, "metadata": revisions["metadata"] + 1}
        if backend == "sqlite":
            after = ciphertexts()
            assert after.keys() == before.keys()
            assert {key for key in before if before[key] != after[key]} == {"metadata"}

        extended = {**snapshot, "extension": "custom mapping field"}
        await storage.save(extended)
        assert await storage.load() == extended
        if backend == "sqlite":
            assert ciphertexts().keys() == {"payload"}

        await storage.clear()
        await storage.save(dict(snapshot))
        opaque_before = dict(storage.domain_revisions())
        assert await storage.mutate(lambda current: current) == snapshot
        await storage.mutate(edit_metadata)
        assert storage.domain_revisions() == {**opaque_before, "payload": opaque_before["payload"] + 1}
        if backend == "sqlite":
            assert ciphertexts().keys() == {"payload"}

    run(scenario())


@pytest.mark.parametrize("backend", ["memory", "sqlite"])
def test_arbitrary_mapping_mutation_stays_in_payload_domain(backend, tmp_path) -> None:
    async def scenario() -> None:
        initial = {"custom": {"bytes": b"\x00\x01", "items": [1, 2, 3]}, "created_at": datetime(2026, 7, 1, tzinfo=UTC)}
        storage = (
            InMemorySessionStorage(initial)
            if backend == "memory"
            else EncryptedSQLiteSessionStorage(tmp_path / "session.sqlite", key="a" * 32)
        )
        if backend == "sqlite":
            await storage.save(initial)
        revisions_before = dict(storage.domain_revisions())
        committed = await storage.mutate(
            lambda payload: {**dict(payload or {}), "custom": {**dict((payload or {})["custom"]), "added": True}}
        )
        assert committed == {**initial, "custom": {**initial["custom"], "added": True}}
        revisions_after = storage.domain_revisions()
        assert revisions_after["payload"] == revisions_before["payload"] + 1
        assert all(
            revisions_after[domain] == revisions_before[domain]
            for domain in ("auth", "peers", "update_state", "metadata")
        )

    run(scenario())


def test_cached_sqlite_mutate_cancellation_waits_for_commit_and_reconciles_cache(tmp_path) -> None:
    async def scenario() -> None:
        backend = PausingSQLiteStorage(tmp_path / "session.sqlite")
        await backend.save({"value": 1})
        storage = _CachedSessionStorage(backend)
        assert await storage.load() == {"value": 1}

        backend.pause("mutate")
        mutation = asyncio.create_task(storage.mutate(lambda payload: {**dict(payload or {}), "value": 2}))
        assert await asyncio.to_thread(backend.operation_started.wait, 2)
        mutation.cancel()
        follower = asyncio.create_task(storage.load())
        await asyncio.sleep(0)
        try:
            assert not mutation.done()
            assert not follower.done()
        finally:
            backend.operation_release.set()

        with pytest.raises(asyncio.CancelledError):
            await mutation
        assert await follower == {"value": 2}
        assert storage.domain_revisions() == backend.domain_revisions()

    run(scenario())


def test_cached_sqlite_save_repeated_cancellation_preserves_first_cancellation_and_reconciles(tmp_path) -> None:
    async def scenario() -> None:
        backend = PausingSQLiteStorage(tmp_path / "session.sqlite")
        await backend.save({"value": 1})
        storage = _CachedSessionStorage(backend)
        assert await storage.load() == {"value": 1}

        backend.pause("save")
        save = asyncio.create_task(storage.save({"value": 2}))
        assert await asyncio.to_thread(backend.operation_started.wait, 2)
        save.cancel("first")
        await asyncio.sleep(0)
        assert not save.done()
        save.cancel("second")
        follower = asyncio.create_task(storage.load())
        await asyncio.sleep(0)
        try:
            assert not save.done()
            assert not follower.done()
        finally:
            backend.operation_release.set()

        with pytest.raises(asyncio.CancelledError) as cancelled:
            await save
        assert str(cancelled.value) == "first"
        assert await follower == {"value": 2}
        assert storage.domain_revisions() == backend.domain_revisions()

    run(scenario())


def test_cached_sqlite_clear_cancellation_waits_for_commit_and_reconciles_cache(tmp_path) -> None:
    async def scenario() -> None:
        backend = PausingSQLiteStorage(tmp_path / "session.sqlite")
        await backend.save({"value": 1})
        storage = _CachedSessionStorage(backend)
        assert await storage.load() == {"value": 1}

        backend.pause("clear")
        clear = asyncio.create_task(storage.clear())
        assert await asyncio.to_thread(backend.operation_started.wait, 2)
        clear.cancel()
        follower = asyncio.create_task(storage.load())
        await asyncio.sleep(0)
        try:
            assert not clear.done()
            assert not follower.done()
        finally:
            backend.operation_release.set()

        with pytest.raises(asyncio.CancelledError):
            await clear
        assert await follower is None
        assert storage.domain_revisions() == backend.domain_revisions()

    run(scenario())


def test_cached_sqlite_close_cancellation_waits_for_backend_and_marks_wrapper_closed(tmp_path) -> None:
    async def scenario() -> None:
        backend = PausingSQLiteStorage(tmp_path / "session.sqlite")
        await backend.save({"value": 1})
        storage = _CachedSessionStorage(backend)
        assert await storage.load() == {"value": 1}

        backend.pause("close")
        close = asyncio.create_task(storage.close())
        assert await asyncio.to_thread(backend.operation_started.wait, 2)
        close.cancel()
        follower = asyncio.create_task(storage.load())
        await asyncio.sleep(0)
        try:
            assert not close.done()
            assert not follower.done()
        finally:
            backend.operation_release.set()

        with pytest.raises(asyncio.CancelledError):
            await close
        with pytest.raises(SessionStorageError, match="closed"):
            await follower
        with pytest.raises(SessionStorageError, match="closed"):
            await backend.load()
        await storage.close()

    run(scenario())


def test_cached_sqlite_cancelled_failed_save_preserves_cache_and_propagates_cancellation(tmp_path) -> None:
    async def scenario() -> None:
        backend = PausingSQLiteStorage(tmp_path / "session.sqlite")
        await backend.save({"value": 1})
        storage = _CachedSessionStorage(backend)
        assert await storage.load() == {"value": 1}
        revisions_before = dict(storage.domain_revisions())

        backend.pause("save", failure=RuntimeError("save failed"))
        save = asyncio.create_task(storage.save({"value": 2}))
        assert await asyncio.to_thread(backend.operation_started.wait, 2)
        save.cancel("cancelled save")
        backend.operation_release.set()

        with pytest.raises(asyncio.CancelledError, match="cancelled save"):
            await save
        assert await storage.load() == {"value": 1}
        assert storage.domain_revisions() == revisions_before
        assert await backend.load() == {"value": 1}

    run(scenario())


@pytest.mark.parametrize("version", [1, 2])
@pytest.mark.parametrize("clear", [False, True])
def test_archived_domain_sessions_preserve_data_and_allow_deletion(tmp_path, version, clear):
    path = tmp_path / "old.sqlite"
    storage = EncryptedSQLiteSessionStorage(path, key="a" * 32)
    original = {"metadata": {"bytes": b"old-session", "count": 4}}
    with closing(sqlite3.connect(path)) as db, db:
        db.execute(
            "CREATE TABLE session_domains (domain TEXT PRIMARY KEY, envelope BLOB NOT NULL, updated_at TEXT NOT NULL)"
        )
        archive = archived_envelope(serialize_session_data(original), version=version, domain="metadata")
        db.execute("INSERT INTO session_domains VALUES ('metadata', ?, 'old')", (archive,))
    assert run(storage.load()) == original
    with closing(sqlite3.connect(path)) as db:
        assert db.execute("SELECT 1 FROM sqlite_master WHERE name='session_key'").fetchone() is None
    if clear:
        assert run(storage.mutate(lambda _: None)) is None
        assert run(storage.load()) is None
    else:
        run(storage.save(original))
        assert run(EncryptedSQLiteSessionStorage(path, key="a" * 32).load()) == original
        with closing(sqlite3.connect(path)) as db:
            assert db.execute("SELECT envelope FROM session_domains").fetchone()[0] != archive


def test_sqlite_replacement_and_clear_can_recover_damaged_rows(tmp_path):
    path = tmp_path / "session.sqlite"
    storage = EncryptedSQLiteSessionStorage(path, key="a" * 32)
    run(storage.save({"value": 1}))
    for clear in (False, True):
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("UPDATE session_domains SET envelope = ?", (b"damaged",))
        if clear:
            run(storage.clear())
            assert run(storage.load()) is None
        else:
            wrong = EncryptedSQLiteSessionStorage(path, key="b" * 32)
            with pytest.raises(SessionEnvelopeError, match="authentication"):
                run(wrong.save({"value": 2}))
            run(storage.save({"value": 2}))
            assert run(storage.load()) == {"value": 2}
    path.unlink()


def test_sqlite_competing_instances_commit_every_mutation(tmp_path):
    async def scenario():
        path = tmp_path / "session.sqlite"
        stores = [EncryptedSQLiteSessionStorage(path, key="a" * 32) for _ in range(4)]

        def increment(record):
            return {"count": (record or {}).get("count", 0) + 1}

        await asyncio.gather(*(store.mutate(increment) for store in stores))
        assert await stores[0].load() == {"count": len(stores)}

    run(scenario())


def test_session_payload_markers_and_malformed_values():
    mapping = {"__miniproto_type__": "datetime", "value": "application data"}
    assert deserialize_session_data(serialize_session_data(mapping)) == mapping
    nested = {"outer": [mapping, {"__miniproto_type__": "mapping", "value": [mapping]}]}
    assert deserialize_session_data(serialize_session_data(nested)) == nested
    old_mapping = {"__miniproto_type__": "mapping", "value": [["ordinary", 1]]}
    archived = json.dumps({"storage_version": 1, "payload": old_mapping}).encode()
    assert deserialize_session_data(archived) == old_mapping
    with pytest.raises(ValueError):
        serialize_session_data({"value": float("nan")})
    with pytest.raises(SessionEnvelopeError):
        deserialize_session_data(b"[]")
    with pytest.raises(SessionEnvelopeError):
        deserialize_session_data(
            b'{"storage_version":1,"payload":{"when":{"__miniproto_type__":"datetime","value":"invalid"}}}'
        )


def test_sibling_ciphertext_requires_its_own_database_key(tmp_path):
    store = EncryptedSQLiteSessionStorage(tmp_path / "test.sqlite", key="a" * 32)
    sibling = store.sibling("other")
    run(store.save({"count": 1}))
    run(sibling.save({"count": 2}))
    with closing(sqlite3.connect(store.path)) as db:
        first = db.execute("SELECT envelope FROM session_domains").fetchone()[0]
    with closing(sqlite3.connect(sibling.path)) as db, db:
        db.execute("UPDATE session_domains SET envelope = ?", (first,))
    with pytest.raises(SessionEnvelopeError, match="authentication"):
        run(sibling.load())


@pytest.mark.parametrize("backend", ["memory", "sqlite"])
def test_cached_partial_reads_and_sparse_edits_preserve_peer_order_and_isolation(backend, tmp_path):
    async def scenario():
        store = (
            InMemorySessionStorage()
            if backend == "memory"
            else EncryptedSQLiteSessionStorage(tmp_path / "session.sqlite", key="a" * 32)
        )
        cache = _CachedSessionStorage(store)
        initial = sample_record()
        base = initial.peers[0]
        peers = tuple(
            replace(base, id=i, raw={"nested": [{"value": f'{{"access_hash":{i}}},[] \\" ✨', "bytes": bytes([i])}]})
            for i in range(1, 8)
        )
        expected = replace(initial, peers=peers, metadata={"nested": [{"value": 1}]})
        await store.save(expected)
        login = await cache._load_without_peers()
        assert login and "peers" not in login
        login["metadata"]["nested"][0]["value"] = 2
        login["auth_key"]["key"] = b"changed"
        selected = await cache._load_with_peers({("user", 5), ("user", 2), ("user", 99)})
        assert selected and [entry["id"] for entry in selected["peers"]] == [2, 5]
        selected["peers"][0]["raw"]["nested"][0]["value"] = "changed"
        assert session_record_from_mapping(await cache.load() or {}) == expected
        before = dict(cache.domain_revisions())

        def transform(payload):
            record = session_record_from_mapping(payload)
            assert [item.id for item in record.peers] == [1, 3, 5, 7]
            first, _, fifth, last = record.peers
            return replace(
                record,
                peers=(
                    replace(first, access_hash=123456789012345),
                    replace(fifth, raw={"short": True}),
                    replace(last, kind="self"),
                    replace(first, id=8),
                ),
                update_state=replace(record.update_state, pts=11),
            )

        keys = {("user", i) for i in (1, 3, 5, 7, 8)} | {("self", 7)}
        assert await cache._commit_update(transform, preserve_peers=False, peer_keys=keys)
        expected = replace(
            expected,
            peers=(
                replace(peers[0], access_hash=123456789012345),
                peers[1],
                peers[3],
                replace(peers[4], raw={"short": True}),
                peers[5],
                replace(peers[6], kind="self"),
                replace(peers[0], id=8),
            ),
            update_state=replace(expected.update_state, pts=11),
        )
        assert cache.domain_revisions() == {
            **before,
            "peers": before["peers"] + 1,
            "update_state": before["update_state"] + 1,
        }
        assert session_record_from_mapping(await cache.load() or {}) == expected
        assert session_record_from_mapping(await store.load() or {}) == expected
        for item in expected.peers:
            read = await cache._load_with_peers({(item.kind, item.id)})
            assert read and session_record_from_mapping(read).peers == (item,)

        revisions = dict(cache.domain_revisions())
        assert await cache._commit_update(
            lambda payload: session_record_from_mapping(payload or {}),
            preserve_peers=False,
            peer_keys={("user", 1), ("self", 7)},
        )
        assert cache.domain_revisions() == revisions
        assert await cache._commit_update(
            lambda payload: replace(session_record_from_mapping(payload or {}), peers=()),
            preserve_peers=False,
            peer_keys={(item.kind, item.id) for item in expected.peers},
        )
        assert session_record_from_mapping(await store.load() or {}).peers == ()
        assert await cache._commit_update(
            lambda payload: replace(session_record_from_mapping(payload or {}), peers=(base,)),
            preserve_peers=False,
            peer_keys={(base.kind, base.id)},
        )
        assert session_record_from_mapping(await cache.load() or {}).peers == (base,)
        assert session_record_from_mapping(await store.load() or {}).peers == (base,)
        await cache.close()

    run(scenario())


@pytest.mark.parametrize("backend", ["memory", "sqlite"])
def test_sparse_transactions_reconcile_competing_writers_and_reject_unrequested_replacements(backend, tmp_path):
    async def scenario():
        path = tmp_path / "session.sqlite"
        store = InMemorySessionStorage() if backend == "memory" else EncryptedSQLiteSessionStorage(path, key="a" * 32)
        writer = store if backend == "memory" else EncryptedSQLiteSessionStorage(path, key="a" * 32)
        cache = _CachedSessionStorage(store)
        initial = sample_record()
        await cache.save(initial)
        before = cache._peer_revisions()
        other = PeerCacheEntry(id=9, kind="channel", access_hash=77)
        keys = {("user", 42)}
        assert (await cache._load_with_peers(keys) or {})["peers"][0]["access_hash"] == 99

        def inject_unrequested(payload):
            record = session_record_from_mapping(payload)
            return replace(record, peers=(other,))

        with pytest.raises(ValueError, match="unrequested"):
            await cache._commit_update(inject_unrequested, preserve_peers=False, peer_keys=keys)
        with pytest.raises(ValueError, match="preserved"):
            await cache._commit_update(inject_unrequested, preserve_peers=True)
        assert cache._peer_revisions() == before
        assert session_record_from_mapping(await store.load() or {}) == initial

        competing = replace(initial, peers=(replace(initial.peers[0], access_hash=102), other), metadata={"new": True})
        await writer.save(competing)

        def merge(payload):
            record = session_record_from_mapping(payload)
            assert record == competing
            return replace(record, peers=(replace(record.peers[0], username="updated"), *record.peers[1:]))

        assert not await cache._commit_update(merge, preserve_peers=False, peer_keys=keys)
        assert cache._peer_revisions()[1] > before[1] + 1
        updated = session_record_from_mapping(await cache.load() or {})
        assert updated.peers == (replace(competing.peers[0], username="updated"), other)
        assert updated.metadata == competing.metadata
        assert updated == session_record_from_mapping(await writer.load() or {})
        await cache.close()
        if backend == "sqlite":
            await writer.close()

    run(scenario())


def test_cached_sparse_sqlite_transaction_rejects_modified_ciphertext_and_rolls_back(tmp_path, monkeypatch):
    async def scenario():
        path = tmp_path / "session.sqlite"
        store = EncryptedSQLiteSessionStorage(path, key="a" * 32)
        cache = _CachedSessionStorage(store)
        initial = sample_record()
        initial = replace(initial, peers=(replace(initial.peers[0], raw={"large": "a" * 300_000}),))
        await cache.save(initial)
        keys = {("user", 42)}
        await cache._load_with_peers(keys)
        before = cache.domain_revisions()
        calls = 0

        def update(payload):
            nonlocal calls
            calls += 1
            record = session_record_from_mapping(payload)
            return replace(record, peers=(replace(record.peers[0], access_hash=333),), metadata={"new": 1})

        encrypt = store._encrypt

        def fail_metadata(plaintext: bytes, *, domain: str) -> bytes:
            if domain == "metadata":
                raise RuntimeError("encryption failed")
            return encrypt(plaintext, domain=domain)

        monkeypatch.setattr(store, "_encrypt", fail_metadata)
        with pytest.raises(RuntimeError, match="encryption failed"):
            await cache._commit_update(update, preserve_peers=False, peer_keys=keys)
        monkeypatch.setattr(store, "_encrypt", encrypt)
        assert calls == 1
        assert session_record_from_mapping(await cache.load() or {}) == initial
        assert session_record_from_mapping(await store.load() or {}) == initial
        assert cache.domain_revisions() == before
        assert await cache._commit_update(update, preserve_peers=False, peer_keys=keys)
        committed = await cache.load()
        assert committed and committed["peers"][0]["access_hash"] == 333
        with closing(sqlite3.connect(path)) as db, db:
            envelope = bytearray(db.execute("SELECT envelope FROM session_domains WHERE domain='peers'").fetchone()[0])
            envelope[len(envelope) // 2] ^= 1
            db.execute("UPDATE session_domains SET envelope=? WHERE domain='peers'", (bytes(envelope),))
        with pytest.raises(SessionEnvelopeError, match="authentication"):
            await cache._commit_update(update, preserve_peers=False, peer_keys=keys)
        assert calls == 2
        assert await cache.load() == committed
        await cache.close()

    run(scenario())


def test_cached_sparse_edits_preserve_literal_markers_and_downgrade_duplicate_aliases_to_full_reads():
    async def scenario():
        record = sample_record()
        peer = record.peers[0]
        other = PeerCacheEntry(id=13, kind="channel", access_hash=33)
        store = InMemorySessionStorage(replace(record, peers=(other, peer)))
        cache = _CachedSessionStorage(store)
        marker = {"__miniproto_type__": "bytes", "value": "literal application data"}

        def add_literal(payload):
            record = session_record_from_mapping(payload)
            assert record.peers == (peer,)
            return replace(record, peers=(replace(peer, raw=marker),))

        keys = {("user", 42), ("self", 42)}
        assert await cache._commit_update(add_literal, preserve_peers=False, peer_keys=keys)
        expected = (other, replace(peer, raw=marker))
        assert session_record_from_mapping(await store.load() or {}).peers == expected
        assert session_record_from_mapping(await cache.load() or {}).peers == expected
        assert not await cache._commit_update(
            lambda payload: session_record_from_mapping(payload or {}), preserve_peers=False, peer_keys=keys
        )
        assert session_record_from_mapping(await cache.load() or {}).peers == expected

        old = replace(record, peers=(peer, other, replace(peer, kind="self")))
        await cache.save(old)
        assert session_record_from_mapping(await cache._load_with_peers({("channel", 13)}) or {}) == old
        assert not await cache._commit_update(
            lambda payload: session_record_from_mapping(payload or {}),
            preserve_peers=False,
            peer_keys={("channel", 13)},
        )
        assert session_record_from_mapping(await store.load() or {}) == old
        await cache.close()

    run(scenario())


@pytest.mark.parametrize("backend", ["memory", "sqlite"])
def test_cached_typed_save_preserves_canonical_bytes_across_batches(backend, tmp_path):
    async def scenario():
        store = (
            InMemorySessionStorage()
            if backend == "memory"
            else EncryptedSQLiteSessionStorage(tmp_path / "session.sqlite", key="a" * 32)
        )
        cache = _CachedSessionStorage(store)
        initial = sample_record()
        peer = initial.peers[0]
        literal = {"__miniproto_type__": "datetime", "value": "literal", "outer": [1, {"nested": bytearray(b"copied")}]}
        expected = replace(
            initial,
            peers=tuple(
                replace(peer, id=i, raw=literal if i == 258 else {"payload": "😊", "nested": [i]})
                for i in range(1, 516)
            ),
        )
        canonical = deserialize_session_data(serialize_session_data(expected))
        await cache.save(expected)
        literal["value"] = "modified after save"
        assert await store.load() == canonical
        assert await cache.load() == canonical
        cached_record = await cache._load_peer_record(2)
        assert cached_record.peers[257].raw
        cached_record.peers[257].raw["outer"][1]["nested"] = "modified in index"
        assert await cache.load() == canonical
        revisions = store.domain_revisions()
        await store.save(canonical)
        assert store.domain_revisions() == revisions
        invalid = replace(initial, peers=(replace(peer, kind=cast(Any, "invalid")),))
        with pytest.raises(ValueError, match="peer kind"):
            await cache.save(invalid)
        assert await cache.load() == canonical
        assert await store.load() == canonical
        await cache.close()

    run(scenario())


def test_sqlite_projected_cursor_observes_login_changes_and_reconciles_despite_cancellation(tmp_path):
    async def scenario():
        path = tmp_path / "session.sqlite"
        store = EncryptedSQLiteSessionStorage(path, key="a" * 32)
        cache = _CachedSessionStorage(store)
        writer = EncryptedSQLiteSessionStorage(path, key="a" * 32)
        initial = sample_record()
        await cache.save(initial)
        before = cache._peer_revisions()
        newer = replace(initial, user=UserIdentity(id=62, username="new"), metadata={"nested": ["from writer"]})
        await writer.save(newer)
        started = threading.Event()
        release = threading.Event()

        def advance(payload):
            record = session_record_from_mapping(payload)
            assert not record.peers and record.user == newer.user
            started.set()
            assert release.wait(timeout=2)
            return replace(
                record, update_state=replace(record.update_state, pts=15), metadata={**record.metadata, "count": 1}
            )

        task = asyncio.create_task(cache._commit_update(advance, preserve_peers=True))
        assert await asyncio.to_thread(started.wait, 2)
        task.cancel("cancelled while committing")
        follower = asyncio.create_task(cache._load_without_peers())
        try:
            await asyncio.sleep(0)
            assert not task.done() and not follower.done()
        finally:
            release.set()
        with pytest.raises(asyncio.CancelledError, match="cancelled while committing"):
            await task
        after = await follower
        assert after and after["metadata"] == {"nested": ["from writer"], "count": 1}
        assert after["user"]["id"] == 62 and after["update_state"]["pts"] == 15
        assert cache._peer_revisions() == (before[0] + 1, before[1])
        after["metadata"]["nested"][0] = "changed"
        assert await cache.load() == await writer.load()
        assert session_record_from_mapping(await cache.load() or {}).peers == initial.peers
        await cache.close()
        await writer.close()

    run(scenario())


def test_cached_opaque_mapping_and_custom_backend_keep_full_transform_inputs():
    class ThirdPartyStorage(InMemorySessionStorage):
        pass

    async def scenario():
        original = sample_record()
        mapping = deserialize_session_data(serialize_session_data(original))
        for store in (InMemorySessionStorage(mapping), ThirdPartyStorage(original)):
            cache = _CachedSessionStorage(store)
            assert await cache._load_with_peers({("user", -1)}) == mapping

            def merge(payload):
                record = session_record_from_mapping(payload)
                assert record == original
                return replace(record, metadata={"changed": True})

            assert not await cache._commit_update(merge, peer_keys={("user", 25)}, preserve_peers=False)
            assert session_record_from_mapping(await cache.load() or {}) == replace(
                original, metadata={"changed": True}
            )
            await cache.close()

    run(scenario())


def large_peer_record() -> SessionRecord:
    initial = sample_record()
    peers = tuple(
        PeerCacheEntry(
            id=i, kind="user", access_hash=i + 100, updated_at=initial.update_state.date, raw={"names": [str(i)]}
        )
        for i in range(1, 161)
    )
    return replace(initial, peers=peers)


@pytest.mark.parametrize("backend", ["memory", "sqlite"])
def test_large_sparse_peer_edits_revert_compact_and_preserve_full_snapshots(backend, tmp_path):
    async def scenario():
        record = large_peer_record()
        store = (
            InMemorySessionStorage()
            if backend == "memory"
            else EncryptedSQLiteSessionStorage(tmp_path / "session.sqlite", key="a" * 32)
        )
        cache = _CachedSessionStorage(store)
        await cache.save(record)
        original = await cache.load()
        expected = list(record.peers)

        async def edit(peer):
            before = cache._peer_revisions()
            previous = expected[peer.id - 1]

            def persist(payload):
                current = session_record_from_mapping(payload)
                assert current.peers == (previous,)
                return replace(current, peers=(peer,))

            assert await cache._commit_update(persist, preserve_peers=False, peer_keys={("user", peer.id)})
            expected[peer.id - 1] = peer
            assert cache._peer_revisions() == (before[0], before[1] + int(peer != previous))
            selection = await cache._load_with_peers({("user", peer.id)})
            assert selection and session_record_from_mapping(selection).peers == (peer,)

        async def verify():
            snapshot = replace(record, peers=tuple(expected))
            assert session_record_from_mapping(await store.load() or {}) == snapshot
            assert session_record_from_mapping(await cache.load() or {}) == snapshot
            assert await cache._load_peer_record(2) == snapshot

        changed = replace(expected[0], raw={"names": ["a much longer name", "✨"], "bytes": b"detached"})
        await edit(changed)
        await edit(changed)
        await verify()
        if type(store) is InMemorySessionStorage:
            assert store._peer_overlay is not None
        await edit(record.peers[0])
        assert await cache.load() == original
        if type(store) is InMemorySessionStorage:
            assert store._peer_overlay is None

        for peer in record.peers[:64]:
            await edit(replace(peer, access_hash=peer.id + 300))
        await verify()
        if type(store) is InMemorySessionStorage:
            assert store._peer_overlay is not None and len(store._peer_overlay.edits or {}) == 64
        await edit(replace(expected[64], raw={"names": ["new"]}))
        await verify()
        if type(store) is InMemorySessionStorage:
            assert store._peer_overlay is None
        await edit(replace(expected[66], raw={"names": ["new"]}))
        await edit(replace(expected[67], raw={"names": ["a" * 65536]}))
        await verify()
        if type(store) is InMemorySessionStorage:
            assert store._peer_overlay is None
        await edit(record.peers[67])
        await verify()
        if type(store) is InMemorySessionStorage:
            assert store._peer_overlay is None
        await edit(replace(expected[-1], raw={"names": ["replacement"]}))
        result = await cache.load()
        assert result
        result["peers"][-1]["raw"]["names"].append("caller edit")
        await verify()
        before = store.domain_revisions()
        await store.save(replace(record, peers=tuple(expected)))
        assert store.domain_revisions() == before
        await verify()
        await cache.close()

    run(scenario())


def test_large_sparse_updates_reconcile_other_writers_and_full_mutation_boundaries():
    async def scenario():
        initial = large_peer_record()
        backend = InMemorySessionStorage(initial)
        first = _CachedSessionStorage(backend)
        second = _CachedSessionStorage(backend)
        for wrapper in (first, second):
            assert await wrapper._load_with_peers({("user", 1)})

        def update_first(payload):
            session = session_record_from_mapping(payload)
            return replace(session, peers=tuple(replace(p, access_hash=991) if p.id == 1 else p for p in session.peers))

        def update_second(payload):
            session = session_record_from_mapping(payload)
            assert session.peers[0].access_hash == 991
            return replace(session, peers=tuple(replace(p, access_hash=992) if p.id == 2 else p for p in session.peers))

        assert await first._commit_update(update_first, preserve_peers=False, peer_keys={("user", 1)})
        assert not await second._commit_update(update_second, preserve_peers=False, peer_keys={("user", 2)})
        assert backend.domain_revisions()["peers"] == 2
        await first._commit_update(
            lambda payload: replace(session_record_from_mapping(payload or {}), metadata={"after_writer": True}),
            preserve_peers=True,
        )
        current = session_record_from_mapping(await first.load() or {})
        assert [peer.access_hash for peer in current.peers[:2]] == [991, 992]
        assert current.metadata == {"after_writer": True}

        def edit_last(payload):
            session = session_record_from_mapping(payload)
            return replace(session, peers=(replace(session.peers[0], raw={"nested": ["pending"]}),))

        assert await first._commit_update(edit_last, preserve_peers=False, peer_keys={("user", 160)})
        before = backend.domain_revisions()
        snapshot = await backend.load()
        assert snapshot and snapshot["peers"][-1]["raw"]["nested"] == ["pending"]

        def abort(payload):
            payload["peers"][-1]["raw"]["nested"].clear()
            raise RuntimeError("abort full mutation")

        with pytest.raises(RuntimeError, match="abort full mutation"):
            await backend.mutate(abort)
        assert await backend.load() == snapshot
        assert await backend.mutate(lambda current: current) == snapshot
        assert backend.domain_revisions() == before
        await backend.save(initial)
        assert backend.domain_revisions()["peers"] == before["peers"] + 1
        assert session_record_from_mapping(await backend.load() or {}) == initial
        await first.close()

    run(scenario())


def test_pending_peer_edits_survive_promotion_marker_escape_and_sibling_reopen():
    async def scenario():
        initial = large_peer_record()
        root = InMemorySessionStorage()
        store = root.sibling("aux")
        cache = _CachedSessionStorage(store)
        await cache.save(initial)

        async def rename(peer_id, name):
            def transform(payload):
                current = session_record_from_mapping(payload)
                return replace(current, peers=(replace(current.peers[0], username=name),))

            assert await cache._commit_update(transform, preserve_peers=False, peer_keys={("user", peer_id)})

        await rename(10, "new_name")
        await rename(12, "second")
        await store._mutate(
            lambda payload: replace(session_record_from_mapping(payload or {}), update_state=UpdateState(pts=20)),
            preserve_peers=True,
        )
        assert (await store.load() or {})["peers"][9]["username"] == "new_name"

        def promote_and_insert(payload):
            current = session_record_from_mapping(payload)
            assert current.peers[0].username == "new_name"
            return replace(
                current, peers=(replace(current.peers[0], kind="self"), PeerCacheEntry(id=201, kind="channel"))
            )

        assert await cache._commit_update(
            promote_and_insert, preserve_peers=False, peer_keys={("user", 10), ("self", 10), ("channel", 201)}
        )
        current = session_record_from_mapping(await store.load() or {})
        assert current.update_state.pts == 20
        assert [(p.kind, p.id) for p in current.peers[-2:]] == [("self", 10), ("channel", 201)]
        assert current.peers[10].username == "second" and current.peers[-2].username == "new_name"

        await rename(2, "third")
        await cache.close()
        reopened = root.sibling("aux")
        assert (await reopened.load() or {})["peers"][1]["username"] == "third"
        cache = _CachedSessionStorage(reopened)
        marker = {"__miniproto_type__": "bytes", "value": "literal"}

        def add_literal(payload):
            current = session_record_from_mapping(payload)
            return replace(current, peers=(replace(current.peers[0], raw=marker),))

        assert await cache._commit_update(add_literal, preserve_peers=False, peer_keys={("user", 3)})
        result = session_record_from_mapping(await reopened.load() or {})
        assert result.peers[1].username == "third"
        assert result.peers[2].raw == marker
        assert result.peers[-2:] == current.peers[-2:]
        await cache.save(initial)
        await rename(3, "pending_clear")
        await cache.clear()
        assert await cache.load() is None and await reopened.load() is None
        await cache.close()
        await root.close()

    run(scenario())


def test_cancelled_sparse_memory_write_publishes_only_committed_peer_edits(monkeypatch):
    async def scenario():
        initial = large_peer_record()
        store = InMemorySessionStorage(initial)
        cache = _CachedSessionStorage(store)
        await cache.load()
        committed, release = asyncio.Event(), asyncio.Event()
        original = store._mutate

        async def pause(*args, **kwargs):
            result = await original(*args, **kwargs)
            committed.set()
            await release.wait()
            return result

        monkeypatch.setattr(store, "_mutate", pause)

        def update(payload):
            record = session_record_from_mapping(payload)
            return replace(record, peers=(replace(record.peers[0], username="committed"),))

        task = asyncio.create_task(cache._commit_update(update, preserve_peers=False, peer_keys={("user", 7)}))
        await asyncio.wait_for(committed.wait(), 2)
        task.cancel("cancelled after commit")
        follower = asyncio.create_task(cache.load())
        try:
            await asyncio.sleep(0)
            assert not follower.done()
        finally:
            release.set()
        with pytest.raises(asyncio.CancelledError, match="cancelled after commit"):
            await task
        snapshot = await follower
        assert snapshot and snapshot["peers"][6]["username"] == "committed"
        assert snapshot == await store.load()
        assert cache.domain_revisions() == store.domain_revisions()
        await cache.close()

    run(scenario())
