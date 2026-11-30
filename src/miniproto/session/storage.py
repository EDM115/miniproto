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
from collections.abc import Callable, Mapping
from contextlib import closing
from dataclasses import fields, is_dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Protocol, cast, runtime_checkable

from miniproto.crypto.native import aes_256_gcm_decrypt, aes_256_gcm_encrypt, xor_bytes
from miniproto.errors import SessionEnvelopeError, SessionStorageError
from miniproto.observability import emit_event, get_logger, record_metric
from miniproto.session.models import SessionRecord, session_record_to_mapping

type SessionPayload = Mapping[str, Any] | SessionRecord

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
        self._domains = _canonical_session_domains(initial)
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
                storage = reopened
                self._siblings[name] = storage
            return storage

    async def load(self) -> Mapping[str, Any] | None:
        """Return a detached current snapshot while holding the storage lock."""
        started = time.perf_counter()
        with self._lock:
            self._ensure_open()
            result = _merge_plaintexts(self._domains) if self._domains else None
        _emit_storage_event("session.load", started, outcome="success", backend="memory", found=result is not None)
        return result

    async def save(self, data: SessionPayload) -> None:
        """Atomically replace state and advance only changed domain revisions.

        Args:
            data: Session mapping or typed record to deep-copy and persist.
        """
        started = time.perf_counter()
        with self._lock:
            self._ensure_open()
            new_domains = _canonical_session_domains(
                data, record_layout=self._domains.keys() == _RECORD_DOMAIN_FIELDS.keys()
            )
            changed = _changed_domain_plaintexts(self._domains, new_domains)
            self._domains = new_domains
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
        started = time.perf_counter()
        with self._lock:
            self._ensure_open()
            current = _merge_plaintexts(self._domains) if self._domains else None
            transformed = _apply_sync_transform(transform, current)
            new_domains = _canonical_session_domains(
                transformed, record_layout=self._domains.keys() == _RECORD_DOMAIN_FIELDS.keys()
            )
            changed = _changed_domain_plaintexts(self._domains, new_domains)
            self._domains = new_domains
            _advance_domain_revisions(self._revisions, changed)
            result = _merge_plaintexts(new_domains) if new_domains else None
        _emit_storage_event("session.mutate", started, outcome="success", backend="memory")
        return result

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
        started = time.perf_counter()
        try:
            result = await asyncio.to_thread(self._load_sync)
        except BaseException as exc:
            _emit_storage_event(
                "session.load", started, outcome="error", backend="sqlite", error_type=type(exc).__name__
            )
            raise
        _emit_storage_event("session.load", started, outcome="success", backend="sqlite", found=result is not None)
        return result

    async def save(self, data: SessionPayload) -> None:
        """Atomically replace changed encrypted domains on a worker thread.

        Args:
            data: Session mapping or typed record to serialize and protect.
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
        started = time.perf_counter()
        try:
            result = await asyncio.to_thread(self._mutate_sync, transform)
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

    def _load_sync(self) -> Mapping[str, Any] | None:
        """Load and decrypt state while holding the backend lock."""
        with self._lock:
            self._ensure_open()
            if not self.path.exists():
                return None
            try:
                with closing(self._connect(read_only=True)) as connection:
                    connection.execute("BEGIN")
                    tables = frozenset(
                        name for (name,) in connection.execute("SELECT name FROM sqlite_master WHERE type = 'table'")
                    )
                    modern = "session_key" in tables and self._read_database_key(connection)
                    domains = self._load_domains(connection, modern=modern, tables=tables)
                    return _merge_plaintexts(domains) if domains else None
            except sqlite3.Error as exc:
                raise SessionStorageError("failed to load session database") from exc

    def _save_sync(self, data: SessionPayload) -> None:
        """Replace the session, reusing unchanged domain ciphertext.

        Args:
            data: Session mapping or record to store.
        """
        with self._lock:
            self._ensure_open()
            self._replace(data, transform=None)

    def _mutate_sync(
        self, transform: Callable[[Mapping[str, Any] | None], SessionPayload | None]
    ) -> Mapping[str, Any] | None:
        """Transform a snapshot inside the write transaction that commits it.

        Args:
            transform: Synchronous callback applied to the current session.
        """
        with self._lock:
            self._ensure_open()
            return self._replace(None, transform=transform)

    def _replace(
        self,
        data: SessionPayload | None,
        *,
        transform: Callable[[Mapping[str, Any] | None], SessionPayload | None] | None,
    ) -> Mapping[str, Any] | None:
        """Commit domain changes and return a detached result for a mutation.

        Args:
            data: Replacement session for a direct save, or None for a mutation.
            transform: Optional callback producing replacement data from the current session.
        """
        self.path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with closing(self._connect()) as connection, connection:
                _ensure_schema(connection)
                connection.execute("BEGIN IMMEDIATE")
                modern = self._read_database_key(connection)
                try:
                    old_domains = self._load_domains(connection, modern=modern)
                except SessionEnvelopeError:
                    if transform is not None or not modern:
                        raise
                    # An authenticated database key permits explicit replacement of damaged rows
                    old_domains = {
                        domain: b"" for (domain,) in connection.execute("SELECT domain FROM session_domains")
                    }
                if transform is not None:
                    current = _merge_plaintexts(old_domains) if old_domains else None
                    data = _apply_sync_transform(transform, current)
                new_domains = _canonical_session_domains(
                    data, record_layout=old_domains.keys() == _RECORD_DOMAIN_FIELDS.keys()
                )
                result = _merge_plaintexts(new_domains) if transform is not None and new_domains else None
                changed = _changed_domain_plaintexts(old_domains, new_domains)
                if not modern and new_domains:
                    self._create_database_key(connection)
                writes = changed if modern else changed | set(new_domains)
                self._apply_domain_changes(connection, new_domains, writes)
        except sqlite3.Error as exc:
            operation = "mutate" if transform is not None else "save"
            raise SessionStorageError(f"failed to {operation} session database") from exc
        _advance_domain_revisions(self._revisions, changed)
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
        self, connection: sqlite3.Connection, *, modern: bool, tables: frozenset[str] = _SESSION_TABLES
    ) -> dict[str, bytes]:
        """Read historical or current rows as authenticated domain plaintexts.

        Args:
            connection: SQLite connection holding a consistent snapshot.
            modern: Whether a version-3 database key header was authenticated.
            tables: Existing tables when reading an archived database.
        """
        rows = (
            connection.execute("SELECT domain, envelope FROM session_domains").fetchall()
            if "session_domains" in tables
            else []
        )
        if rows:
            domains: dict[str, bytes] = {}
            legacy_version = None
            for domain, envelope in rows:
                if not isinstance(domain, str) or not isinstance(envelope, bytes):
                    raise SessionEnvelopeError("invalid session domain row")
                if modern:
                    domains[domain] = self._decrypt(envelope, domain=domain)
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
    ) -> None:
        """Apply ordered encrypted domain upserts/deletes and remove legacy storage.

        Args:
            connection: Open SQLite transaction connection.
            new_domains: Serialized plaintext payloads keyed by logical domain.
            changed: Domains to upsert or delete in deterministic order.
        """
        connection.execute("DELETE FROM session_records WHERE name = ?", (_DEFAULT_RECORD_NAME,))
        now = datetime.now(UTC).isoformat()
        for domain in _ordered_session_domains(changed):
            plaintext = new_domains.get(domain)
            if plaintext is None:
                connection.execute("DELETE FROM session_domains WHERE domain = ?", (domain,))
                continue
            envelope = self._encrypt(plaintext, domain=domain)
            connection.execute(
                """
                INSERT INTO session_domains (domain, envelope, updated_at)
                VALUES (?, ?, ?)
                ON CONFLICT(domain) DO UPDATE SET envelope = excluded.envelope, updated_at = excluded.updated_at
                """,
                (domain, envelope, now),
            )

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


def _merge_plaintexts(domains: Mapping[str, bytes]) -> dict[str, Any]:
    """Combine serialized domains into a fresh session mapping.

    Args:
        domains: Authenticated or freshly serialized domain bytes.
    """
    result: dict[str, Any] = {}
    for plaintext in domains.values():
        result.update(deserialize_session_data(plaintext))
    return result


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
        document = json.loads(payload.decode(), object_hook=_decode_json_object)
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


def _canonical_session_domains(data: SessionPayload | None, *, record_layout: bool = False) -> dict[str, bytes]:
    """Serialize every logical domain, treating ``None`` as no stored domains.

    Args:
        data: Optional session mapping or typed record to serialize by domain.
        record_layout: Retain the existing split-record layout when its complete field set survives a mapping update.
    """
    if data is None:
        return {}
    mapping = _normalize_session_payload(data)
    if isinstance(data, SessionRecord) or (record_layout and mapping.keys() == _SESSION_RECORD_KEYS):
        return {
            domain: serialize_session_data(payload)
            for domain, payload in _split_session_record_mapping_domains(mapping).items()
        }
    return {"payload": serialize_session_data(mapping)}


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
        return {str(key): _encode_json_value(item, document=document) for key, item in value.items()}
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
