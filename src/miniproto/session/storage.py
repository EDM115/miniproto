"""Copy-isolated in-memory and authenticated encrypted SQLite session storage."""

from __future__ import annotations

import asyncio
import base64
import hashlib
import hmac
import inspect
import json
import logging
import os
import re
import secrets
import sqlite3
import threading
import time
from array import array
from collections.abc import Callable, Mapping, Set
from contextlib import closing
from dataclasses import dataclass, fields, is_dataclass
from datetime import UTC, datetime
from itertools import batched
from pathlib import Path
from typing import Any, Protocol, cast, runtime_checkable

from miniproto.crypto.native import aes_256_gcm_decrypt, aes_256_gcm_encrypt, xor_bytes
from miniproto.errors import SessionEnvelopeError, SessionStorageError
from miniproto.observability import emit_event, get_logger, record_metric
from miniproto.session.models import (
    PeerCacheEntry,
    SessionRecord,
    _peer_cache_entry_from_mapping,
    _peer_cache_entry_to_mapping,
    _record_fields,
    session_record_from_mapping,
    session_record_to_mapping,
)

type SessionPayload = Mapping[str, Any] | SessionRecord

type _Snapshot = tuple[dict[str, Any] | None, _PeerDomain | None]
type _PeerKey = tuple[str, int]


@dataclass(slots=True, repr=False)
class _PreparedRecord:
    """Serialized domains prepared once before handing a cached save to a worker.

    Attributes:
        domains: Fully detached canonical domain bytes of a typed record.
        projection: Peer snapshot to publish after the write succeeds.
    """

    domains: dict[str, bytes]
    projection: _PeerProjection


_SERIALIZATION_VERSION = 1
_ESCAPED_MAPPING_VERSION = 2
_LEGACY_ENVELOPE_VERSION = 1
_DOMAIN_ENVELOPE_VERSION = 2
_V3_HEADER = b"MPS\x03"
_DATABASE_KEY_CONTEXT = b"miniproto-sqlite-v3/pbkdf2-sha256/aes-256-gcm\0"
_SESSION_TABLES = frozenset({"session_key", "session_domains", "session_records"})
_DATABASE_KEY_SCHEMA = "CREATE TABLE IF NOT EXISTS session_key (id INTEGER PRIMARY KEY CHECK (id = 1), salt BLOB NOT NULL, verifier BLOB NOT NULL)"
_DEFAULT_RECORD_NAME = "default"
_JSON_TYPE_KEY = "__miniproto_type__"
_PEER_BLOB_CHUNK = 128 * 1024
_KDF_SALT = b"miniproto-session-storage-v1"
_KDF_ITERATIONS = 200_000
_NONCE_SIZE = 32
_MAC_CONTEXT = b"miniproto-session-envelope-v1\0"
_TABLE_SCHEMA = """
CREATE TABLE IF NOT EXISTS session_records (
    name TEXT PRIMARY KEY,
    envelope BLOB NOT NULL,
    updated_at TEXT NOT NULL
)
"""
_DOMAIN_TABLE_SCHEMA = """
CREATE TABLE IF NOT EXISTS session_domains (
    domain TEXT PRIMARY KEY,
    envelope BLOB NOT NULL,
    updated_at TEXT NOT NULL
)
"""
_RECORD_DOMAIN_FIELDS = {
    "auth": {"version", "dc_id", "auth_key", "dc_options", "user"},
    "metadata": {"metadata"},
    "peers": {"peers"},
    "update_state": {"update_state"},
}
_KNOWN_SESSION_DOMAINS = ("auth", "peers", "update_state", "metadata", "payload")
_SESSION_RECORD_KEYS = frozenset(
    {"version", "dc_id", "auth_key", "dc_options", "user", "update_state", "peers", "metadata"}
)
_LOGGER = get_logger("session.storage")
_SIBLING_NAME_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*\Z")


@runtime_checkable
class SessionStorage(Protocol):
    """Async session persistence contract with atomic synchronous transforms."""

    async def load(self) -> Mapping[str, Any] | None:
        """Load a detached snapshot or ``None`` when no session is stored."""
        ...

    async def save(self, data: SessionPayload) -> None:
        """Replace stored state using a detached copy of ``data``.

        Args:
            data: Session mapping or typed record to persist.
        """
        ...

    async def mutate(
        self, transform: Callable[[Mapping[str, Any] | None], SessionPayload | None]
    ) -> Mapping[str, Any] | None:
        """Atomically apply a synchronous transform to an isolated current snapshot.

        Args:
            transform: Synchronous callback receiving detached stored data and returning replacement data. Returning ``None`` clears the session.

        Returns:
            A detached snapshot of the committed replacement, or ``None`` after clearing.
        """
        ...

    def domain_revisions(self) -> Mapping[str, int]:
        """Return detached, instance-local change counters per logical domain.

        Counters increase after logical changes through this instance. They are neither persisted nor a signal of writes through other storage instances.
        """
        ...

    async def clear(self) -> None:
        """Delete the stored session and advance revisions for removed domains."""
        ...

    async def close(self) -> None:
        """Close this storage instance to later load, save, mutate and clear operations.

        ``sibling`` and ``domain_revisions`` remain available after closure.
        """
        ...


class InMemorySessionStorage:
    """Thread-safe in-process storage that snapshots all values by serialization."""

    def __init__(self, initial: SessionPayload | None = None) -> None:
        """Initialize optional state and independent per-domain revision counters.

        Args:
            initial: Optional mapping or typed record copied into initial storage state.
        """
        self._lock = threading.RLock()
        self._closed = False
        self._revisions = _new_domain_revisions()
        # A split peer snapshot consists of the serialized base plus its committed copy-on-write edits
        self._domains = _canonical_session_domains(initial)
        self._peer_overlay: _PeerDomain | None = None
        self._siblings: dict[str, InMemorySessionStorage] = {}

    def sibling(self, name: str) -> InMemorySessionStorage:
        """Return a stable independent named in-memory sibling storage.

        Raises:
            ValueError: If the portable sibling name contains unsafe characters.

        Args:
            name: Portable sibling identifier used as the stable lookup key.
        """
        _validate_sibling_name(name)
        with self._lock:
            storage = self._siblings.get(name)
            if storage is None or storage._closed:
                reopened = InMemorySessionStorage()
                if storage is not None:
                    reopened._domains = storage._domains.copy()
                    reopened._peer_overlay = storage._peer_overlay
                storage = reopened
                self._siblings[name] = storage
            return storage

    async def load(self) -> Mapping[str, Any] | None:
        """Return a detached current snapshot while holding the storage lock."""
        return (await self._read(defer_peers=False))[0]

    async def _read(self, *, defer_peers: bool) -> _Snapshot:
        """Read a consistent snapshot with optional deferred peer decoding.

        Args:
            defer_peers: Return the current peer domain separately for lazy client reads.
        """
        started = time.perf_counter()
        with self._lock:
            self._ensure_open()
            result = _snapshot(self._domains, defer_peers=defer_peers, overlay=self._peer_overlay)
        _emit_storage_event("session.load", started, outcome="success", backend="memory", found=result[0] is not None)
        return result

    async def save(self, data: SessionPayload) -> None:
        """Atomically replace state and advance only changed domain revisions.

        Args:
            data: Session mapping or typed record to deep-copy and persist.
        """
        await self._save(data)

    async def _save(self, data: SessionPayload | _PreparedRecord) -> None:
        """Save a public payload or pre-serialized typed record.

        Args:
            data: Replacement session or detached domains prepared by the client cache.
        """
        started = time.perf_counter()
        with self._lock:
            self._ensure_open()
            new_domains = _canonical_session_domains(
                data, record_layout=self._domains.keys() == _RECORD_DOMAIN_FIELDS.keys()
            )
            changed = self._replacement_changes(new_domains)
            self._domains = new_domains
            self._peer_overlay = None
            _advance_domain_revisions(self._revisions, changed)
        _emit_storage_event("session.save", started, outcome="success", backend="memory")

    async def mutate(
        self, transform: Callable[[Mapping[str, Any] | None], SessionPayload | None]
    ) -> Mapping[str, Any] | None:
        """Run a synchronous transform atomically against an isolated snapshot.

        Awaitable transforms are rejected so locks are never held across an await.

        Args:
            transform: Synchronous callback receiving a detached current snapshot and returning replacement state, or ``None`` to clear it.

        Returns:
            A detached committed snapshot or ``None`` after clearing.

        Raises:
            TypeError: If the transform returns an awaitable or unsupported payload.
            SessionStorageError: If storage is closed.
        """
        return await self._mutate(transform, preserve_peers=False)

    async def _mutate(
        self,
        transform: Callable[[Mapping[str, Any] | None], SessionPayload | None],
        *,
        preserve_peers: bool,
        projection: _PeerProjection | None = None,
    ) -> Mapping[str, Any] | None:
        """Commit a mutation, optionally retaining the serialized peer domain outside the transform

        Args:
            transform: Synchronous mutation of the current isolated storage payload.
            preserve_peers: Skip rewriting the peer domain when the mutation changes only the update cursor.
            projection: Optional private peer selection and reconciliation state for this transaction.
        """
        started = time.perf_counter()
        with self._lock:
            self._ensure_open()
            new_domains, result = _transform_domains(
                self._domains,
                transform,
                preserve_peers=preserve_peers,
                projection=projection,
                overlay=self._peer_overlay,
                allow_overlay=type(self) is InMemorySessionStorage,
            )
            committed = projection.committed if projection is not None else None
            if committed is not None or preserve_peers:
                # A no-op keeps the identical immutable snapshot, including its pending edits
                next_overlay = self._peer_overlay
                if committed is not None:
                    next_overlay = committed if committed.edits else None
                changed = _changed_domain_plaintexts(self._domains, new_domains)
                if self._peer_overlay is not next_overlay:
                    changed.add("peers")
            else:
                next_overlay = None
                changed = self._replacement_changes(new_domains)
            self._domains = new_domains
            self._peer_overlay = next_overlay
            _advance_domain_revisions(self._revisions, changed)
        _emit_storage_event("session.mutate", started, outcome="success", backend="memory")
        return result

    def _replacement_changes(self, replacement: dict[str, bytes]) -> set[str]:
        """Compare a full replacement against committed bytes, including any sparse peer edits.

        Args:
            replacement: Newly serialized domains about to replace the current state.
        """
        changed = _changed_domain_plaintexts(self._domains, replacement)
        if self._peer_overlay is not None and (peers := replacement.get("peers")) is not None:
            if self._peer_overlay.matches(peers):
                changed.discard("peers")
            else:
                changed.add("peers")
        return changed

    def domain_revisions(self) -> Mapping[str, int]:
        """Return a detached revision mapping safe to inspect without locking callers."""
        with self._lock:
            return dict(self._revisions)

    async def clear(self) -> None:
        """Discard all state and advance revisions for every previously stored domain."""
        started = time.perf_counter()
        with self._lock:
            self._ensure_open()
            changed = set(self._domains)
            self._domains = {}
            self._peer_overlay = None
            _advance_domain_revisions(self._revisions, changed)
        _emit_storage_event("session.clear", started, outcome="success", backend="memory")

    async def close(self) -> None:
        """Close load, save, mutate and clear; sibling lookup and revisions remain available."""
        with self._lock:
            self._closed = True

    def _ensure_open(self) -> None:
        """Raise when a lifecycle operation targets already closed storage."""
        if self._closed:
            raise SessionStorageError("session storage is closed")


class EncryptedSQLiteSessionStorage:
    """Thread-safe SQLite persistence with per-domain authenticated encryption.

    AES-256-GCM authenticates each domain with a key derived from the database salt and supplied key material. Reads and writes run on worker threads. SQLite ``BEGIN IMMEDIATE`` serializes mutations. Legacy single-record payloads migrate to separate encrypted domains on the next replacement or mutation.

    Cancelling a direct async call can leave its worker running and a write may still commit. The client storage wrapper waits for backend completion and reconciles its cache before propagating cancellation.
    """

    def __init__(self, path: str | os.PathLike[str], key: bytes | str | None = None) -> None:
        """Open a lazy encrypted database using explicit or environment key material.

        Args:
            path: SQLite database path created lazily on first write.
            key: Secret bytes/text or ``None`` to read ``MINIPROTO_SESSION_KEY``.

        Raises:
            ValueError: If no key is supplied or its material is under 16 bytes.
        """
        resolved_key = key if key is not None else os.environ.get("MINIPROTO_SESSION_KEY")
        if not resolved_key:
            raise ValueError("EncryptedSQLiteSessionStorage requires a key or MINIPROTO_SESSION_KEY")
        key_material = resolved_key.encode() if isinstance(resolved_key, str) else bytes(resolved_key)
        if len(key_material) < 16:
            raise ValueError("EncryptedSQLiteSessionStorage key must be at least 16 bytes")
        self.path = Path(path)
        self._key_material = key_material
        self._database_salt: bytes | None = None
        self._database_key: bytes | None = None
        self._database_verifier: bytes | None = None
        self._legacy_keys: tuple[bytes, bytes] | None = None
        self._lock = threading.RLock()
        self._closed = False
        self._revisions = _new_domain_revisions()

    def sibling(self, name: str) -> EncryptedSQLiteSessionStorage:
        """Create a sibling database with its own salt and encryption key.

        Raises:
            ValueError: If ``name`` contains unsafe path characters.

        Args:
            name: Portable suffix used to construct the sibling database filename.
        """
        _validate_sibling_name(name)
        suffix = self.path.suffix
        path = self.path.with_name(f"{self.path.stem}-{name}{suffix}")
        return EncryptedSQLiteSessionStorage(path, self._key_material)

    async def load(self) -> Mapping[str, Any] | None:
        """Load and authenticate a detached session snapshot on a worker thread.

        Raises:
            SessionEnvelopeError: If encrypted content cannot be authenticated or decoded.
            SessionStorageError: If SQLite loading fails or storage is closed.
        """
        return (await self._read(defer_peers=False))[0]

    async def _read(self, *, defer_peers: bool) -> _Snapshot:
        """Read an authenticated transaction with optional deferred peer decoding.

        Args:
            defer_peers: Return the authenticated peer domain separately for lazy client reads.
        """
        started = time.perf_counter()
        try:
            result = await asyncio.to_thread(self._load_sync, defer_peers=defer_peers)
        except BaseException as exc:
            _emit_storage_event(
                "session.load", started, outcome="error", backend="sqlite", error_type=type(exc).__name__
            )
            raise
        _emit_storage_event("session.load", started, outcome="success", backend="sqlite", found=result[0] is not None)
        return result

    async def save(self, data: SessionPayload) -> None:
        """Atomically replace changed encrypted domains on a worker thread.

        Args:
            data: Session mapping or typed record to serialize and protect.
        """
        await self._save(data)

    async def _save(self, data: SessionPayload | _PreparedRecord) -> None:
        """Save a public payload or pre-serialized typed record.

        Args:
            data: Replacement session or detached domains prepared by the client cache.
        """
        started = time.perf_counter()
        try:
            await asyncio.to_thread(self._save_sync, data)
        except BaseException as exc:
            _emit_storage_event(
                "session.save", started, outcome="error", backend="sqlite", error_type=type(exc).__name__
            )
            raise
        _emit_storage_event("session.save", started, outcome="success", backend="sqlite")

    async def mutate(
        self, transform: Callable[[Mapping[str, Any] | None], SessionPayload | None]
    ) -> Mapping[str, Any] | None:
        """Atomically transform detached state under SQLite's write transaction.

        The synchronous transform runs on a worker thread while the backend lock and ``BEGIN IMMEDIATE`` transaction prevent competing writes from losing updates.

        Args:
            transform: Synchronous callback receiving a detached current snapshot and returning replacement state, or ``None`` to clear it.

        Returns:
            A detached committed snapshot or ``None`` after clearing.

        Raises:
            TypeError: If the transform returns an awaitable or unsupported payload.
            SessionStorageError: If storage is closed or a SQLite operation fails.
        """
        return await self._mutate(transform, preserve_peers=False)

    async def _mutate(
        self,
        transform: Callable[[Mapping[str, Any] | None], SessionPayload | None],
        *,
        preserve_peers: bool,
        projection: _PeerProjection | None = None,
    ) -> Mapping[str, Any] | None:
        """Commit under the backend lock and authenticate every domain even when retaining peers

        Args:
            transform: Synchronous mutation of the current isolated storage payload.
            preserve_peers: Skip rewriting the peer domain when the mutation changes only the update cursor.
            projection: Optional private peer selection and reconciliation state for this transaction.
        """
        started = time.perf_counter()
        try:
            result = await asyncio.to_thread(
                self._mutate_sync, transform, preserve_peers=preserve_peers, projection=projection
            )
        except BaseException as exc:
            _emit_storage_event(
                "session.mutate", started, outcome="error", backend="sqlite", error_type=type(exc).__name__
            )
            raise
        _emit_storage_event("session.mutate", started, outcome="success", backend="sqlite")
        return result

    def domain_revisions(self) -> Mapping[str, int]:
        """Return local copy-safe revisions advanced after successful writes."""
        with self._lock:
            return dict(self._revisions)

    async def clear(self) -> None:
        """Delete both legacy and domain rows transactionally on a worker thread."""
        started = time.perf_counter()
        try:
            await asyncio.to_thread(self._clear_sync)
        except BaseException as exc:
            _emit_storage_event(
                "session.clear", started, outcome="error", backend="sqlite", error_type=type(exc).__name__
            )
            raise
        _emit_storage_event("session.clear", started, outcome="success", backend="sqlite")

    async def close(self) -> None:
        """Mark storage closed under the backend lock, after any active locked operation.

        Workers that acquire the lock after closure fail, even if queued earlier. ``sibling`` and ``domain_revisions`` remain usable.
        """
        await asyncio.to_thread(self._close_sync)

    def _load_sync(self, *, defer_peers: bool) -> _Snapshot:
        """Load and decrypt state while holding the backend lock.

        Args:
            defer_peers: Return complete current peer domains separately for lazy client reads.
        """
        with self._lock:
            self._ensure_open()
            if not self.path.exists():
                return None, None
            try:
                with closing(self._connect(read_only=True)) as connection:
                    connection.execute("BEGIN")
                    tables = frozenset(
                        name for (name,) in connection.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
                    )
                    modern = "session_key" in tables and self._read_database_key(connection)
                    domains = self._load_domains(connection, modern=modern, tables=tables)
                    return _snapshot(domains, defer_peers=modern and defer_peers)
            except sqlite3.Error as exc:
                raise SessionStorageError("failed to load session database") from exc

    def _save_sync(self, data: SessionPayload | _PreparedRecord) -> None:
        """Replace the session, reusing unchanged domain ciphertext.

        Args:
            data: Session mapping or record to store.
        """
        with self._lock:
            self._ensure_open()
            self._replace(
                data, transform=None, projection=data.projection if isinstance(data, _PreparedRecord) else None
            )

    def _mutate_sync(
        self,
        transform: Callable[[Mapping[str, Any] | None], SessionPayload | None],
        *,
        preserve_peers: bool = False,
        projection: _PeerProjection | None = None,
    ) -> Mapping[str, Any] | None:
        """Transform a snapshot inside the write transaction that commits it.

        Args:
            transform: Synchronous callback applied to the current session.
            preserve_peers: Exclude peers from the private cursor-only callback and result.
            projection: Optional private peer selection and reconciliation state for this transaction.
        """
        with self._lock:
            self._ensure_open()
            return self._replace(None, transform=transform, preserve_peers=preserve_peers, projection=projection)

    def _replace(
        self,
        data: SessionPayload | _PreparedRecord | None,
        *,
        transform: Callable[[Mapping[str, Any] | None], SessionPayload | None] | None,
        preserve_peers: bool = False,
        projection: _PeerProjection | None = None,
    ) -> Mapping[str, Any] | None:
        """Commit domain changes and return a detached result for a mutation.

        Args:
            data: Replacement session for a direct save, or None for a mutation.
            transform: Optional callback producing replacement data from the current session.
            preserve_peers: Keep the authenticated peer domain intact on cursor-only changes.
            projection: Optional private peer selection and reconciliation state for this transaction.
        """
        self.path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with closing(self._connect()) as connection, connection:
                _ensure_schema(connection)
                connection.execute("BEGIN IMMEDIATE")
                modern = self._read_database_key(connection)
                try:
                    old_domains = self._load_domains(connection, modern=modern, projection=projection)
                except SessionEnvelopeError:
                    if transform is not None or not modern:
                        raise
                    # An authenticated database key permits explicit replacement of damaged rows
                    old_domains = {
                        domain: b"" for (domain,) in connection.execute("SELECT domain FROM session_domains")
                    }
                if transform is None:
                    new_domains = _canonical_session_domains(
                        data, record_layout=old_domains.keys() == _RECORD_DOMAIN_FIELDS.keys()
                    )
                    result = None
                else:
                    new_domains, result = _transform_domains(
                        old_domains,
                        transform,
                        preserve_peers=modern and preserve_peers,
                        projection=projection if modern else None,
                    )
                changed = _changed_domain_plaintexts(old_domains, new_domains)
                if not modern and new_domains:
                    self._create_database_key(connection)
                writes = changed if modern else changed | set(new_domains)
                written_peers = self._apply_domain_changes(connection, new_domains, writes)
        except sqlite3.Error as exc:
            operation = "mutate" if transform is not None else "save"
            raise SessionStorageError(f"failed to {operation} session database") from exc
        _advance_domain_revisions(self._revisions, changed)
        if projection is not None and projection.committed is not None:
            envelope = written_peers or projection.envelope
            # Small rows are cheaper to authenticate directly than through a second query and incremental BLOB I/O
            projection.committed.envelope = envelope if envelope and len(envelope) > _PEER_BLOB_CHUNK else None
            projection.committed.salt = self._database_salt
        return result

    def _read_database_key(self, connection: sqlite3.Connection) -> bool:
        """Authenticate the database key before trusting or replacing domain rows.

        Args:
            connection: Open SQLite connection for the current transaction.
        """
        row = connection.execute("SELECT salt, verifier FROM session_key WHERE id = 1").fetchone()
        if row is None:
            return False
        salt, verifier = row
        if not isinstance(salt, bytes) or len(salt) != 32 or not isinstance(verifier, bytes):
            raise SessionEnvelopeError("invalid session database key header")
        expected = self._key_verifier(salt)
        if not hmac.compare_digest(expected, verifier):
            raise SessionEnvelopeError("session database key authentication failed")
        return True

    def _key_verifier(self, salt: bytes) -> bytes:
        """Derive and cache separate encryption and verification values for a database.

        Args:
            salt: Random salt stored in the database header.
        """
        if self._database_salt != salt or self._database_verifier is None:
            root_key = hashlib.pbkdf2_hmac("sha256", self._key_material, _DATABASE_KEY_CONTEXT + salt, _KDF_ITERATIONS)
            self._database_key = hmac.digest(root_key, b"encryption", "sha256")
            self._database_verifier = hmac.digest(root_key, b"key-verifier", "sha256")
            self._database_salt = salt
        return self._database_verifier

    def _create_database_key(self, connection: sqlite3.Connection) -> None:
        """Initialize the key header in the same transaction as the first version-3 write.

        Args:
            connection: SQLite transaction receiving the key header.
        """
        salt = secrets.token_bytes(32)
        connection.execute("INSERT INTO session_key VALUES (1, ?, ?)", (salt, self._key_verifier(salt)))

    def _load_domains(
        self,
        connection: sqlite3.Connection,
        *,
        modern: bool,
        tables: frozenset[str] = _SESSION_TABLES,
        projection: _PeerProjection | None = None,
    ) -> dict[str, bytes]:
        """Read historical or current rows as authenticated domain plaintexts.

        Args:
            connection: SQLite connection holding a consistent snapshot.
            modern: Whether a version-3 database key header was authenticated.
            tables: Existing tables when reading an archived database.
            projection: Optional cached peer snapshot for complete authenticated envelope comparisons.
        """
        domains: dict[str, bytes] = {}
        # Reuse a prior authentication only for the same key, domain and byte-for-byte identical envelope
        if (
            modern
            and projection is not None
            and (previous := projection.previous) is not None
            and previous.envelope is not None
            and previous.salt == self._database_salt
            and _matches_peer_envelope(connection, previous.envelope)
        ):
            projection.envelope = previous.envelope
            domains["peers"] = previous.plaintext
            rows = connection.execute(
                "SELECT domain, envelope FROM session_domains WHERE domain COLLATE BINARY IS NOT 'peers'"
            ).fetchall()
        elif "session_domains" in tables:
            rows = connection.execute("SELECT domain, envelope FROM session_domains").fetchall()
        else:
            rows = []
        if rows or domains:
            legacy_version = None
            for domain, envelope in rows:
                if not isinstance(domain, str) or not isinstance(envelope, bytes):
                    raise SessionEnvelopeError("invalid session domain row")
                if modern:
                    domains[domain] = self._decrypt(envelope, domain=domain)
                    if domain == "peers" and projection is not None:
                        projection.envelope = envelope
                else:
                    version, plaintext = self._decrypt_legacy(envelope, domain=domain)
                    if legacy_version is not None and legacy_version != version:
                        raise SessionEnvelopeError("mixed legacy session envelope versions")
                    legacy_version = version
                    if version == _LEGACY_ENVELOPE_VERSION and not (domain == "payload" and len(rows) == 1):
                        fields = _RECORD_DOMAIN_FIELDS.get(domain)
                        if fields is None or fields != deserialize_session_data(plaintext).keys():
                            raise SessionEnvelopeError("legacy session envelope fields do not match their domain")
                    domains[domain] = plaintext
            return domains
        if "session_records" not in tables:
            return {}
        row = connection.execute(
            "SELECT envelope FROM session_records WHERE name = ?", (_DEFAULT_RECORD_NAME,)
        ).fetchone()
        if row is None:
            return {}
        if modern:
            raise SessionEnvelopeError("unexpected legacy record in a current session database")
        _, plaintext = self._decrypt_legacy(row[0], domain=None)
        return _canonical_session_domains(deserialize_session_data(plaintext), record_layout=True)

    def _apply_domain_changes(
        self, connection: sqlite3.Connection, new_domains: Mapping[str, bytes], changed: set[str]
    ) -> bytes | None:
        """Apply ordered encrypted domain upserts/deletes and remove legacy storage.

        Args:
            connection: Open SQLite transaction connection.
            new_domains: Serialized plaintext payloads keyed by logical domain.
            changed: Domains to upsert or delete in deterministic order.
        """
        connection.execute("DELETE FROM session_records WHERE name = ?", (_DEFAULT_RECORD_NAME,))
        now = datetime.now(UTC).isoformat()
        peer_envelope = None
        for domain in _ordered_session_domains(changed):
            plaintext = new_domains.get(domain)
            if plaintext is None:
                connection.execute("DELETE FROM session_domains WHERE domain = ?", (domain,))
                continue
            envelope = self._encrypt(plaintext, domain=domain)
            if domain == "peers":
                peer_envelope = envelope
            connection.execute(
                """
                INSERT INTO session_domains (domain, envelope, updated_at)
                VALUES (?, ?, ?)
                ON CONFLICT(domain) DO UPDATE SET envelope = excluded.envelope, updated_at = excluded.updated_at
                """,
                (domain, envelope, now),
            )
        return peer_envelope

    def _clear_sync(self) -> None:
        """Delete all stored rows under an immediate transaction."""
        with self._lock:
            self._ensure_open()
            if not self.path.exists():
                return
            connection = self._connect()
            try:
                _ensure_schema(connection)
                connection.execute("BEGIN IMMEDIATE")
                old_domains = {domain for (domain,) in connection.execute("SELECT domain FROM session_domains")}
                if not old_domains:
                    try:
                        old_domains.update(self._load_domains(connection, modern=False))
                    except SessionEnvelopeError:
                        # A damaged single-record archive cannot identify its affected domains
                        old_domains.update(_KNOWN_SESSION_DOMAINS)
                connection.execute("DELETE FROM session_key")
                connection.execute("DELETE FROM session_records WHERE name = ?", (_DEFAULT_RECORD_NAME,))
                connection.execute("DELETE FROM session_domains")
                connection.commit()
            except sqlite3.Error as exc:
                connection.rollback()
                raise SessionStorageError("failed to clear session database") from exc
            finally:
                connection.close()
            _advance_domain_revisions(self._revisions, old_domains)

    def _close_sync(self) -> None:
        """Mark this backend closed while holding its lifecycle lock."""
        with self._lock:
            self._closed = True

    def _ensure_open(self) -> None:
        """Raise when a caller uses encrypted storage after closure."""
        if self._closed:
            raise SessionStorageError("session storage is closed")

    def _connect(self, *, read_only: bool = False) -> sqlite3.Connection:
        """Open an existing archive for reading or a private session file for writes.

        Args:
            read_only: Open without creating tables or modifying the main database.
        """
        if os.name != "nt":
            flags = os.O_RDONLY if read_only else os.O_WRONLY | os.O_CREAT
            descriptor = os.open(self.path, flags | os.O_NOFOLLOW, 0o600)
            try:
                if not read_only:
                    os.fchmod(descriptor, 0o600)
            finally:
                os.close(descriptor)
        connection = (
            sqlite3.connect(self.path.absolute().as_uri() + "?mode=ro", uri=True)
            if read_only
            else sqlite3.connect(self.path)
        )
        connection.execute("PRAGMA foreign_keys = ON")
        return connection

    def _encrypt(self, plaintext: bytes, *, domain: str) -> bytes:
        """Encrypt a domain and authenticate its row name and format version.

        Args:
            plaintext: Serialized domain bytes.
            domain: Logical row receiving this envelope.
        """
        assert self._database_key is not None
        nonce = secrets.token_bytes(12)
        return (
            _V3_HEADER + nonce + aes_256_gcm_encrypt(plaintext, self._database_key, nonce, _V3_HEADER + domain.encode())
        )

    def _decrypt(self, envelope: bytes, *, domain: str) -> bytes:
        """Verify the row binding and return the original plaintext.

        Args:
            envelope: Version-3 domain envelope.
            domain: Expected logical row.
        """
        assert self._database_key is not None
        if not envelope.startswith(_V3_HEADER) or len(envelope) < len(_V3_HEADER) + 12 + 16:
            raise SessionEnvelopeError("invalid session envelope header")
        offset = len(_V3_HEADER)
        try:
            return aes_256_gcm_decrypt(
                envelope[offset + 12 :],
                self._database_key,
                envelope[offset : offset + 12],
                _V3_HEADER + domain.encode(),
            )
        except ValueError as exc:
            raise SessionEnvelopeError("session envelope authentication failed") from exc

    def _decrypt_legacy(self, envelope_bytes: bytes, *, domain: str | None) -> tuple[int, bytes]:
        """Authenticate historical HMAC envelopes for reading and migration.

        Args:
            envelope_bytes: Version-1 or version-2 envelope read from disk.
            domain: Logical row name, or None for a single-record archive.
        """
        if not isinstance(envelope_bytes, bytes):
            raise SessionEnvelopeError("invalid legacy session envelope")
        envelope = _decode_envelope(envelope_bytes)
        version = envelope["version"]
        envelope_domain = envelope.get("domain")
        if version == _DOMAIN_ENVELOPE_VERSION and envelope_domain != domain:
            raise SessionEnvelopeError("session envelope domain does not match its database row")
        if self._legacy_keys is None:
            self._legacy_keys = _derive_keys(self._key_material)
        encryption_key, mac_key = self._legacy_keys
        nonce = _b64decode(envelope["nonce"], "nonce")
        ciphertext = _b64decode(envelope["payload"], "payload")
        tag = _b64decode(envelope["tag"], "tag")
        if len(nonce) != _NONCE_SIZE:
            raise SessionEnvelopeError("invalid legacy session nonce length")
        expected_tag = hmac.new(
            mac_key,
            _mac_input(
                nonce, ciphertext, version=version, domain=str(envelope_domain) if envelope_domain is not None else None
            ),
            hashlib.sha256,
        ).digest()
        if not hmac.compare_digest(tag, expected_tag):
            raise SessionEnvelopeError("session envelope authentication failed")
        return version, xor_bytes(ciphertext, _keystream(encryption_key, nonce, len(ciphertext)))


# The indexed path accepts only the canonical array wrapper written by this serializer
_PEER_PREFIX = b'{"payload":{"peers":['
_PEER_SUFFIX = b']},"storage_version":1}'
_MIN_OVERLAY_PEERS = 128
_MAX_OVERLAY_PEERS = 64
_MAX_OVERLAY_BYTES = 64 * 1024
_PEER_FIELDS = frozenset(
    {"id", "kind", "username", "phone", "access_hash", "raw", "updated_at", "username_observed_at"}
)


@dataclass(slots=True, repr=False)
class _PeerDomain:
    """Indexed peer snapshot over immutable JSON bytes and optional copy-on-write replacements.

    Attributes:
        plaintext: Serialized base domain, always complete for SQLite transactions.
        edits: Bounded replacements by ordinal for the built-in memory backend only.
        positions: Canonical peer identity to array position, absent until the first targeted read.
        offsets: Byte offsets of peer values and a sentinel one past the last separator.
        unindexed: Whether irregular, duplicate or archived entries require full-record semantics.
        envelope: Previously authenticated ciphertext for exact comparisons in SQLite transactions.
        salt: Verified database salt associated with that ciphertext.
    """

    plaintext: bytes
    positions: dict[_PeerKey, int] | None = None
    offsets: array[int] | None = None
    unindexed: bool = False
    envelope: bytes | None = None
    salt: bytes | None = None
    edits: dict[int, bytes] | None = None

    def _entry(self, index: int) -> bytes:
        """Return the committed JSON bytes of one peer without copying the complete array.

        Args:
            index: Durable peer position in the indexed base array.
        """
        if self.edits is not None and (edited := self.edits.get(index)) is not None:
            return edited
        offsets = self.offsets
        assert offsets is not None
        return self.plaintext[offsets[index] : offsets[index + 1] - 1]

    def decode(self) -> dict[str, Any]:
        """Decode a detached full snapshot, replacing edited values without building a second serialized array."""
        result = deserialize_session_data(self.plaintext)
        if self.edits is not None:
            peers = result["peers"]
            for index, value in self.edits.items():
                peers[index] = json.loads(value, object_hook=_decode_json_object)
        return result

    def matches(self, replacement: bytes) -> bool:
        """Compare a contiguous replacement to the edited array without allocating a second serialized copy.

        Args:
            replacement: Canonical peer domain serialized by a full save or mutation.
        """
        if not self.edits:
            return self.plaintext == replacement
        offsets = self.offsets
        assert offsets is not None
        base = memoryview(self.plaintext)
        start = cursor = 0
        for index, entry in sorted(self.edits.items()):
            unchanged = base[start : offsets[index]]
            if not replacement.startswith(unchanged, cursor):
                return False
            cursor += len(unchanged)
            if not replacement.startswith(entry, cursor):
                return False
            cursor += len(entry)
            start = offsets[index + 1] - 1
        return len(replacement) - cursor == len(base) - start and replacement.startswith(base[start:], cursor)

    def _index(self) -> bool:
        """Locate complete peer JSON values once, rejecting noncanonical shapes and duplicate identities."""
        if self.positions is not None:
            return True
        if self.unindexed:
            return False
        self.unindexed = True
        data = self.plaintext
        if not data.startswith(_PEER_PREFIX) or not data.endswith(_PEER_SUFFIX) or not data.isascii():
            return False
        # The JSON decoder locates each object's exact end even with escaped quotes or nested arrays
        source = data.decode("ascii")
        decode = json.JSONDecoder(object_hook=_decode_json_object).raw_decode
        start = len(_PEER_PREFIX)
        stop = len(data) - len(_PEER_SUFFIX)
        positions: dict[_PeerKey, int] = {}
        offsets = array("Q", [start])
        while start < stop:
            try:
                value, end = decode(source, start)
                if type(value) is not dict or value.keys() != _PEER_FIELDS:
                    return False
                peer = _peer_cache_entry_from_mapping(value)
            except (TypeError, ValueError, KeyError, AttributeError, OverflowError):
                return False
            key = peer.kind, peer.id
            if key in positions or (
                peer.kind in ("user", "self") and ("self" if peer.kind == "user" else "user", peer.id) in positions
            ):
                return False
            positions[key] = len(positions)
            offsets.append(end + 1)
            if end == stop:
                break
            if end >= stop - 1 or source[end] != ",":
                return False
            start = end + 1
        self.positions = positions
        self.offsets = offsets
        self.unindexed = False
        return True

    def select(self, keys: Set[_PeerKey]) -> list[dict[str, Any]] | None:
        """Decode only matching entries in canonical order, falling back for irregular records.

        Args:
            keys: Exact identities requested by a private reader or mutation.
        """
        if not self._index():
            return None
        positions = self.positions
        assert positions is not None
        ordered = sorted(positions[key] for key in keys if key in positions)
        return [json.loads(self._entry(index), object_hook=_decode_json_object) for index in ordered]

    def replace(self, keys: Set[_PeerKey], replacement: bytes, *, allow_overlay: bool) -> _PeerDomain:
        """Splice canonical peer edits into an independent snapshot without mutating the old index.

        Args:
            keys: Identities the callback may replace, insert or remove.
            replacement: Serialized domain containing only the callback's chosen peers.
            allow_overlay: Permit bounded replacements without rebuilding the array in canonical memory storage.
        """
        positions = self.positions
        offsets = self.offsets
        assert positions is not None and offsets is not None
        edited = _PeerDomain(replacement)
        if not edited._index():
            return self._replace_extended(keys, replacement)
        assert edited.positions is not None and edited.offsets is not None
        if not edited.positions.keys() <= keys:
            raise ValueError("peer mutation returned an unrequested identity")
        removed = {key for key in keys if key in positions and key not in edited.positions}
        changes: dict[int, bytes | None] = {positions[key]: None for key in removed}
        appended: dict[_PeerKey, bytes] = {}
        for key, index in edited.positions.items():
            value = replacement[edited.offsets[index] : edited.offsets[index + 1] - 1]
            previous = positions.get(key)
            if previous is None:
                appended[key] = value
            elif self._entry(previous) != value:
                changes[previous] = value
        if not changes and not appended:
            return self
        if (
            allow_overlay
            and not removed
            and not appended
            and len(positions) >= _MIN_OVERLAY_PEERS
            and len(changes) <= _MAX_OVERLAY_PEERS
        ):
            edits = self.edits.copy() if self.edits else {}
            for index, value in changes.items():
                assert value is not None
                if value == self.plaintext[offsets[index] : offsets[index + 1] - 1]:
                    edits.pop(index, None)
                else:
                    edits[index] = value
            # Count both the replacement and the superseded bytes retained in the base
            if (
                len(edits) <= _MAX_OVERLAY_PEERS
                and sum(len(value) + offsets[index + 1] - offsets[index] - 1 for index, value in edits.items())
                <= _MAX_OVERLAY_BYTES
            ):
                return _PeerDomain(self.plaintext, positions, offsets, edits=edits or None)
        if self.edits:
            # Fold prior replacements and this transaction's changes into the same contiguous rebuild
            changes = {**self.edits, **changes}
        if removed:
            updated_positions = {key: i for i, key in enumerate(key for key in positions if key not in removed)}
        else:
            updated_positions = positions.copy() if appended else positions
        for key in appended:
            updated_positions[key] = len(updated_positions)
        # Copy unchanged runs as views, adjusting offsets only after a variable-length edit
        data = memoryview(self.plaintext)
        chunks: list[bytes | memoryview] = [_PEER_PREFIX]
        new_offsets = array("Q", [len(_PEER_PREFIX)])
        first = 0
        for index in [*sorted(changes), len(positions)]:
            if first < index:
                if len(new_offsets) > 1:
                    chunks.append(b",")
                chunks.append(data[offsets[first] : offsets[index] - 1])
                shift = new_offsets[-1] - offsets[first]
                run = offsets[first + 1 : index + 1]
                new_offsets.extend((offset + shift for offset in run) if shift else run)
            value = changes.get(index)
            if value is not None:
                if len(new_offsets) > 1:
                    chunks.append(b",")
                chunks.append(value)
                new_offsets.append(new_offsets[-1] + len(value) + 1)
            first = index + 1
        for value in appended.values():
            if len(new_offsets) > 1:
                chunks.append(b",")
            chunks.append(value)
            new_offsets.append(new_offsets[-1] + len(value) + 1)
        chunks.append(_PEER_SUFFIX)
        return _PeerDomain(b"".join(chunks), updated_positions, new_offsets)

    def _replace_extended(self, keys: Set[_PeerKey], replacement: bytes) -> _PeerDomain:
        """Preserve the extended escaping format when a changed peer introduces a literal type marker.

        Args:
            keys: Exact identities available to the callback.
            replacement: Serialized replacement peer collection.
        """
        changes = deserialize_session_data(replacement)["peers"]
        edited = {(item["kind"], item["id"]): item for item in changes}
        if len(edited) != len(changes) or not edited.keys() <= keys:
            raise ValueError("peer mutation returned an unrequested or duplicate identity")
        all_peers = self.decode()["peers"]
        current = {(item["kind"], item["id"]): item for item in all_peers}
        for key in keys:
            if key not in edited:
                current.pop(key, None)
        current.update(edited)
        return _PeerDomain(serialize_session_data({"peers": list(current.values())}))


@dataclass(slots=True, repr=False)
class _PeerProjection:
    """Transaction-local peer selection published to the cache only after commit.

    Attributes:
        previous: Last authenticated client snapshot, if any.
        prior_fields: Non-peer fields known by the client before this transaction.
        external_auth: Whether a competing writer changed the login or route.
        keys: Exact identities to edit, or None to retain the full peer domain untouched.
        committed: Peer domain that accompanies the callback's non-peer result.
        external: Whether the transaction discovered an edit made outside this cache.
        envelope: Authenticated ciphertext observed before the transform, published only after commit.
        metadata: Freshly serialized metadata for lazy client reads after a partial commit.
    """

    previous: _PeerDomain | None
    keys: Set[_PeerKey] | None
    prior_fields: Mapping[str, Any] | None = None
    external_auth: bool = False
    committed: _PeerDomain | None = None
    external: bool = False
    envelope: bytes | None = None
    metadata: bytes | None = None


def _matches_peer_envelope(connection: sqlite3.Connection, expected: bytes) -> bool:
    """Compare every byte of the peer BLOB against the authenticated envelope under the write lock.

    Args:
        connection: SQLite handle holding an immediate transaction.
        expected: Previously authenticated bytes for this database key and peer row.
    """
    try:
        # A nonstandard schema can shadow SQLite's rowid, which blobopen requires
        rows = connection.execute(
            """SELECT rowid, typeof(envelope) FROM session_domains
            WHERE domain COLLATE BINARY = 'peers'
              AND NOT EXISTS (SELECT 1 FROM pragma_table_xinfo('session_domains') WHERE name COLLATE NOCASE = 'rowid')"""
        ).fetchmany(2)
        if len(rows) != 1 or rows[0][1] != "blob":
            return False
        with connection.blobopen("session_domains", "envelope", rows[0][0], readonly=True) as blob:
            if len(blob) != len(expected):
                return False
            size = _PEER_BLOB_CHUNK
            return all(blob.read(size) == expected[offset : offset + size] for offset in range(0, len(expected), size))
    except sqlite3.OperationalError:
        # Nonstandard schemas without a rowid still work through the normal authenticated read
        return False


def _snapshot(domains: dict[str, bytes], *, defer_peers: bool, overlay: _PeerDomain | None = None) -> _Snapshot:
    """Split off the peer domain only for a complete, authenticated record.

    Args:
        domains: Canonical plaintexts from a single transaction.
        defer_peers: Keep the peer domain serialized for a private client read.
        overlay: Committed in-memory replacements relative to the stored peer bytes.
    """
    if not domains:
        return None, None
    if (defer_peers or overlay is not None) and domains.keys() == _RECORD_DOMAIN_FIELDS.keys():
        fields = _merge_plaintexts({key: value for key, value in domains.items() if key != "peers"})
        if defer_peers:
            return fields, overlay or _PeerDomain(domains["peers"])
        assert overlay is not None
        fields.update(overlay.decode())
        return fields, None
    return _merge_plaintexts(domains), None


def _merge_plaintexts(domains: Mapping[str, bytes]) -> dict[str, Any]:
    """Combine serialized domains into a fresh session mapping.

    Args:
        domains: Authenticated or freshly serialized domain bytes.
    """
    result: dict[str, Any] = {}
    for plaintext in domains.values():
        result.update(deserialize_session_data(plaintext))
    return result


def _transform_domains(
    domains: dict[str, bytes],
    transform: Callable[[Mapping[str, Any] | None], SessionPayload | None],
    *,
    preserve_peers: bool,
    projection: _PeerProjection | None = None,
    overlay: _PeerDomain | None = None,
    allow_overlay: bool = False,
) -> tuple[dict[str, bytes], dict[str, Any] | None]:
    """Keep the peer domain opaque in cursor-only transactions on a complete split record

    The private cursor path omits peers from both the transform input and its result. Public mutations, opaque mappings and legacy migrations always use the full snapshot.

    Args:
        domains: Session domains loaded for this transaction.
        transform: Synchronous mutation of the current isolated storage payload.
        preserve_peers: Skip rewriting the peer domain when the mutation changes only the update cursor.
        projection: Optional private peer selection and reconciliation state for this transaction.
        overlay: Prior committed memory edits visible to this transaction.
        allow_overlay: Whether this backend supports retaining bounded sparse replacements.
    """
    split = domains.keys() == _RECORD_DOMAIN_FIELDS.keys()
    selected = None
    peers = None
    if projection is not None and not split:
        projection.external = projection.previous is not None
    if split and projection is not None:
        peers = projection.previous
        if overlay is not None:
            projection.external = peers is not None and peers is not overlay
            peers = overlay
        elif peers is None or peers.edits or peers.plaintext != domains["peers"]:
            projection.external = peers is not None
            if peers is None and projection.prior_fields is not None and "peers" in projection.prior_fields:
                # A public full mutation may have left only a decoded peer list in the wrapper
                projection.external = projection.prior_fields["peers"] != deserialize_session_data(
                    domains["peers"]
                ).get("peers")
            peers = _PeerDomain(domains["peers"])
        if projection.keys is not None and not projection.external:
            selected = peers.select(projection.keys)
    partial = split and (preserve_peers or selected is not None)
    payload, _ = _snapshot(domains, defer_peers=partial, overlay=overlay)
    if projection is not None and projection.prior_fields is not None:
        previous = projection.prior_fields
        projection.external_auth = payload is None or any(
            previous.get(key) != payload.get(key) for key in _RECORD_DOMAIN_FIELDS["auth"]
        )
    if selected is not None:
        assert payload is not None
        payload["peers"] = selected
    transformed = _apply_sync_transform(transform, payload)
    if partial and (not isinstance(transformed, SessionRecord) or (preserve_peers and transformed.peers)):
        raise ValueError("partial mutation cannot clear the session or replace preserved peers")
    replacement = _canonical_session_domains(transformed, record_layout=split)
    if partial:
        changed_peers = replacement.pop("peers")
        if projection is not None:
            assert peers is not None
            if selected is not None:
                assert projection.keys is not None
                peers = peers.replace(projection.keys, changed_peers, allow_overlay=allow_overlay)
            projection.committed = peers
        replacement["peers"] = domains["peers"] if peers is None else peers.plaintext
    if partial and projection is not None:
        # The next cursor transform will read metadata inside its own transaction
        projection.metadata = replacement["metadata"]
        result = _merge_plaintexts({key: replacement[key] for key in ("auth", "update_state")})
    else:
        result, _ = _snapshot(replacement, defer_peers=partial)
    return replacement, result


def _validate_sibling_name(name: str) -> None:
    """Allow portable sibling names only, preventing path traversal or separators.

    Args:
        name: Candidate sibling identifier to validate.
    """
    if _SIBLING_NAME_RE.fullmatch(name) is None:
        raise ValueError("session sibling name must contain only letters, numbers, '.', '_' or '-'")


def serialize_session_data(data: SessionPayload) -> bytes:
    """Encode a mapping or record into versioned canonical JSON bytes.

    Args:
        data: Mapping or typed session record to encode.

    Raises:
        TypeError: If the payload or any nested value is not serializable.
    """
    document: dict[str, Any] = {"storage_version": _SERIALIZATION_VERSION}
    document["payload"] = _encode_json_value(_normalize_session_payload(data), document=document)
    return json.dumps(document, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def deserialize_session_data(payload: bytes) -> dict[str, Any]:
    """Decode versioned canonical session JSON into a new plain mapping.

    Args:
        payload: Versioned canonical JSON bytes.

    Raises:
        SessionEnvelopeError: If JSON encoding or storage version is invalid, or the decoded payload is not a mapping.
    """
    try:
        # Metadata containing only plain JSON can bypass per-dictionary Python callbacks
        document = (
            json.loads(payload.decode())
            if b"__miniproto_type__" not in payload and b"\\u" not in payload
            else json.loads(payload.decode(), object_hook=_decode_json_object)
        )
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SessionEnvelopeError("session payload is not valid JSON") from exc
    except (ValueError, TypeError) as exc:
        raise SessionEnvelopeError("invalid typed session value") from exc
    if (
        not isinstance(document, dict)
        or type(document.get("storage_version")) is not int
        or document["storage_version"] not in (_SERIALIZATION_VERSION, _ESCAPED_MAPPING_VERSION)
    ):
        raise SessionEnvelopeError("unsupported session payload version")
    decoded = document.get("payload")
    if document["storage_version"] == _ESCAPED_MAPPING_VERSION:
        try:
            decoded = _restore_literal_mappings(decoded)
        except (TypeError, ValueError) as exc:
            raise SessionEnvelopeError("invalid escaped session mapping") from exc
    if not isinstance(decoded, Mapping):
        raise SessionEnvelopeError("session payload must decode to a mapping")
    return dict(cast("Mapping[str, Any]", decoded))


def _normalize_session_payload(data: SessionPayload) -> Mapping[str, Any]:
    """Accept only typed records or mappings as session payloads.

    Args:
        data: Candidate session payload to normalize.
    """
    if isinstance(data, SessionRecord):
        return session_record_to_mapping(data)
    if isinstance(data, Mapping):
        return cast("Mapping[str, Any]", data)
    raise TypeError("session data must be a mapping or SessionRecord")


def _split_session_record_mapping_domains(payload: Mapping[str, Any]) -> dict[str, Mapping[str, Any]]:
    """Split canonical record fields into auth, peers, update and metadata domains.

    Args:
        payload: Canonical session-record mapping to partition.
    """
    return {
        "auth": {
            "version": payload.get("version"),
            "dc_id": payload.get("dc_id"),
            "auth_key": payload.get("auth_key"),
            "dc_options": payload.get("dc_options", ()),
            "user": payload.get("user"),
        },
        "peers": {"peers": payload.get("peers", ())},
        "update_state": {"update_state": payload.get("update_state")},
        "metadata": {"metadata": payload.get("metadata", {})},
    }


def _new_domain_revisions() -> dict[str, int]:
    """Initialize every known domain revision at zero."""
    return dict.fromkeys(_KNOWN_SESSION_DOMAINS, 0)


def _canonical_session_domains(
    data: SessionPayload | _PreparedRecord | None, *, record_layout: bool = False
) -> dict[str, bytes]:
    """Serialize every logical domain, treating ``None`` as no stored domains.

    Args:
        data: Optional session mapping or typed record to serialize by domain.
        record_layout: Retain the existing split-record layout when its complete field set survives a mapping update.
    """
    if data is None:
        return {}
    if isinstance(data, _PreparedRecord):
        return data.domains
    if isinstance(data, SessionRecord):
        return _record_domains(data)
    mapping = _normalize_session_payload(data)
    if record_layout and mapping.keys() == _SESSION_RECORD_KEYS:
        return {
            domain: serialize_session_data(payload)
            for domain, payload in _split_session_record_mapping_domains(mapping).items()
        }
    return {"payload": serialize_session_data(mapping)}


def _record_domains(record: SessionRecord, *, validate: bool = False) -> dict[str, bytes]:
    """Serialize a typed record in bounded batches while preserving the original canonical domain format.

    Args:
        record: Session to encode.
        validate: Reapply model conversions before caching a typed save.
    """
    fields = _record_fields(record)
    if validate:
        fields = _record_fields(session_record_from_mapping(fields))
    domains = _split_session_record_mapping_domains(fields)
    return {
        "auth": serialize_session_data(domains["auth"]),
        "peers": _serialize_peers(record.peers, validate=validate),
        "update_state": serialize_session_data(domains["update_state"]),
        "metadata": serialize_session_data(domains["metadata"]),
    }


def _serialize_peers(peers: tuple[PeerCacheEntry, ...], *, validate: bool) -> bytes:
    """Encode an ordered array without materializing every peer mapping and JSON marker at once.

    Args:
        peers: Durable peer records in canonical order.
        validate: Apply the same model conversions as a cached record round trip.
    """
    if not peers:
        return _PEER_PREFIX + _PEER_SUFFIX
    document: dict[str, Any] = {"storage_version": _SERIALIZATION_VERSION}
    chunks = [_PEER_PREFIX]
    for batch in batched(peers, 256, strict=False):
        entries = [_peer_cache_entry_to_mapping(peer) for peer in batch]
        if validate:
            entries = [_peer_cache_entry_to_mapping(_peer_cache_entry_from_mapping(entry)) for entry in entries]
        encoded = _encode_json_value(entries, document=document)
        if len(chunks) > 1:
            chunks.append(b",")
        chunks.append(json.dumps(encoded, sort_keys=True, separators=(",", ":"), allow_nan=False)[1:-1].encode())
    chunks.append(_PEER_SUFFIX if document["storage_version"] == _SERIALIZATION_VERSION else b']},"storage_version":2}')
    return b"".join(chunks)


def _changed_domain_plaintexts(old_domains: Mapping[str, bytes], new_domains: Mapping[str, bytes]) -> set[str]:
    """Return domains whose serialized plaintext changed, appeared or disappeared.

    Args:
        old_domains: Previous domain plaintexts keyed by domain.
        new_domains: Replacement domain plaintexts keyed by domain.
    """
    return {
        domain
        for domain in old_domains.keys() | new_domains.keys()
        if old_domains.get(domain) != new_domains.get(domain)
    }


def _advance_domain_revisions(revisions: dict[str, int], changed: set[str]) -> None:
    """Increment local revisions only for changed logical domains.

    Args:
        revisions: Mutable local revision counters to advance.
        changed: Logical domains whose serialized plaintext changed.
    """
    for domain in changed:
        revisions[domain] = revisions.get(domain, 0) + 1


def _ordered_session_domains(domains: set[str]) -> tuple[str, ...]:
    """Order known domains deterministically before unknown extension domains.

    Args:
        domains: Domain names to order for transactional persistence.
    """
    known = tuple(domain for domain in _KNOWN_SESSION_DOMAINS if domain in domains)
    return (*known, *sorted(domains - set(_KNOWN_SESSION_DOMAINS)))


def _apply_sync_transform(
    transform: Callable[[Mapping[str, Any] | None], SessionPayload | None], payload: Mapping[str, Any] | None
) -> SessionPayload | None:
    """Run a transform and reject awaitables before storage locks span an await.

    Args:
        transform: Candidate synchronous mutation callback.
        payload: Detached current snapshot supplied to the callback.
    """
    transformed = transform(payload)
    if inspect.isawaitable(transformed):
        close = getattr(transformed, "close", None)
        if callable(close):
            close()
        raise TypeError("session mutation transform must be synchronous")
    return transformed


def _encode_json_value(value: object, *, document: dict[str, Any]) -> object:
    """Recursively encode supported session values with bytes/date type markers.

    Args:
        value: Supported scalar, collection, datetime, dataclass or session model value.
        document: Owning session document, upgraded if an application mapping uses a reserved key.
    """
    if value is None or type(value) in (str, int, float, bool):
        return value
    if type(value) is dict and _JSON_TYPE_KEY not in value:
        return {
            str(key): item
            if item is None or type(item) in (str, int, float, bool)
            else _encode_json_value(item, document=document)
            for key, item in value.items()
        }
    if type(value) is list or type(value) is tuple:
        return [
            item
            if item is None or type(item) in (str, int, float, bool)
            else _encode_json_value(item, document=document)
            for item in value
        ]
    if isinstance(value, bytes | bytearray | memoryview):
        return {_JSON_TYPE_KEY: "bytes", "value": _b64encode(bytes(value))}
    if isinstance(value, datetime):
        normalized = value if value.tzinfo is not None else value.replace(tzinfo=UTC)
        return {_JSON_TYPE_KEY: "datetime", "value": normalized.isoformat()}
    if isinstance(value, SessionRecord):
        return _encode_json_value(session_record_to_mapping(value), document=document)
    if isinstance(value, Mapping):
        encoded = {str(key): _encode_json_value(item, document=document) for key, item in value.items()}
        if _JSON_TYPE_KEY in encoded:
            document["storage_version"] = _ESCAPED_MAPPING_VERSION
            return {_JSON_TYPE_KEY: "mapping", "value": sorted(encoded.items())}
        return encoded
    if isinstance(value, list | tuple):
        return [_encode_json_value(item, document=document) for item in value]
    if isinstance(value, str | int | float):
        return value
    if is_dataclass(value) and not isinstance(value, type):
        return _encode_json_value(
            {field.name: getattr(value, field.name) for field in fields(value)}, document=document
        )
    raise TypeError(f"session value of type {type(value).__name__} is not serializable")


def _decode_json_object(value: dict[str, Any]) -> object:
    """Restore a typed object once the JSON decoder has decoded all its children.

    Args:
        value: Decoded JSON object from the session payload.
    """
    marker = value.get(_JSON_TYPE_KEY)
    if marker == "bytes":
        return _b64decode(str(value.get("value")), "bytes")
    if marker == "datetime":
        return _parse_datetime(str(value.get("value")))
    return value


def _restore_literal_mappings(value: object) -> object:
    """Restore escaped application keys in payloads that use the extended format.

    Args:
        value: Decoded session value, including any escaped application mappings.
    """
    if isinstance(value, list):
        return [_restore_literal_mappings(item) for item in value]
    if isinstance(value, dict):
        if value.get(_JSON_TYPE_KEY) == "mapping" and value.keys() == {_JSON_TYPE_KEY, "value"}:
            return {key: _restore_literal_mappings(item) for key, item in value["value"]}
        return {key: _restore_literal_mappings(item) for key, item in value.items()}
    return value


def _decode_envelope(envelope_bytes: bytes) -> Mapping[str, Any]:
    """Validate versioned envelope structure and supported crypto algorithm labels.

    Args:
        envelope_bytes: Raw JSON envelope bytes read from SQLite.
    """
    try:
        envelope = json.loads(envelope_bytes.decode())
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SessionEnvelopeError("session envelope is not valid JSON") from exc
    if not isinstance(envelope, Mapping):
        raise SessionEnvelopeError("session envelope must be a mapping")
    version = envelope.get("version")
    if type(version) is not int or version not in (_LEGACY_ENVELOPE_VERSION, _DOMAIN_ENVELOPE_VERSION):
        raise SessionEnvelopeError("unsupported session envelope version")
    fields = {"version", "cipher", "kdf", "mac", "payload", "nonce", "tag"}
    if version == _DOMAIN_ENVELOPE_VERSION:
        fields.add("domain")
    if envelope.keys() != fields or not all(isinstance(envelope[field], str) for field in fields - {"version"}):
        raise SessionEnvelopeError("invalid legacy session envelope fields")
    if (envelope["cipher"], envelope["mac"], envelope["kdf"]) != (
        "hmac-sha256-ctr",
        "hmac-sha256",
        "pbkdf2-hmac-sha256",
    ):
        raise SessionEnvelopeError("unsupported session envelope algorithms")
    return envelope


def _ensure_schema(connection: sqlite3.Connection) -> None:
    """Create legacy and domain session tables if absent.

    Args:
        connection: Open SQLite connection whose schema is initialized.
    """
    connection.execute(_TABLE_SCHEMA)
    connection.execute(_DOMAIN_TABLE_SCHEMA)
    connection.execute(_DATABASE_KEY_SCHEMA)


def _derive_keys(key_material: bytes) -> tuple[bytes, bytes]:
    """Derive separate fixed-size encryption and MAC keys with PBKDF2-HMAC-SHA256.

    Args:
        key_material: Validated secret session key bytes.
    """
    derived = hashlib.pbkdf2_hmac("sha256", key_material, _KDF_SALT, _KDF_ITERATIONS, dklen=64)
    return derived[:32], derived[32:]


def _mac_input(nonce: bytes, ciphertext: bytes, *, version: int, domain: str | None) -> bytes:
    """Bind envelope version, optional domain, nonce and ciphertext into the authenticated input.

    Args:
        nonce: Fresh envelope nonce.
        ciphertext: Encrypted domain bytes authenticated by the MAC.
        version: Envelope format version selecting legacy or domain-bound input.
        domain: Logical domain authenticated by version 2 or ``None`` for version 1.
    """
    prefix = _MAC_CONTEXT + version.to_bytes(2, "big")
    if version == _DOMAIN_ENVELOPE_VERSION:
        if domain is None:
            raise ValueError("version-2 session envelopes require a domain")
        encoded_domain = domain.encode("utf-8")
        prefix += len(encoded_domain).to_bytes(2, "big") + encoded_domain
    return prefix + nonce + ciphertext


def _keystream(key: bytes, nonce: bytes, length: int) -> bytes:
    """Expand HMAC-SHA256 blocks into exactly ``length`` stream bytes.

    Args:
        key: Derived stream-encryption key.
        nonce: Per-envelope nonce incorporated in every HMAC block.
        length: Required output stream length in bytes.
    """
    output = bytearray()
    counter = 0
    while len(output) < length:
        output.extend(hmac.new(key, nonce + counter.to_bytes(8, "big"), hashlib.sha256).digest())
        counter += 1
    return bytes(output[:length])


def _b64encode(value: bytes) -> str:
    """Encode envelope binary fields as standard ASCII base64.

    Args:
        value: Binary envelope field to encode.
    """
    return base64.b64encode(value).decode("ascii")


def _b64decode(value: str, field_name: str) -> bytes:
    """Strictly decode a named envelope base64 field.

    Args:
        value: ASCII base64 field value.
        field_name: Envelope field name included in validation errors.
    """
    try:
        return base64.b64decode(value.encode("ascii"), validate=True)
    except (ValueError, UnicodeEncodeError) as exc:
        raise SessionEnvelopeError(f"session envelope field {field_name} is not valid base64") from exc


def _parse_datetime(value: str) -> datetime:
    """Parse an ISO timestamp, preserving aware timezones and assuming UTC for naive values.

    Args:
        value: ISO-8601 datetime text from canonical session JSON.
    """
    parsed = datetime.fromisoformat(value)
    return parsed if parsed.tzinfo is not None else parsed.replace(tzinfo=UTC)


def _emit_storage_event(event: str, started: float, *, outcome: str, **fields: object) -> None:
    """Record duration metrics and structured success or failure telemetry.

    Args:
        event: Stable storage event name used for telemetry.
        started: Monotonic start timestamp used to calculate milliseconds elapsed.
        outcome: Operation outcome used for log severity and metric attributes.
        **fields: Additional non-secret structured telemetry fields.
    """
    duration_ms = (time.perf_counter() - started) * 1000
    record_metric(f"{event}.duration", duration_ms, unit="ms", attributes={"outcome": outcome})
    emit_event(
        _LOGGER,
        logging.ERROR if outcome == "error" else logging.DEBUG,
        event,
        outcome=outcome,
        duration_ms=duration_ms,
        **fields,
    )
