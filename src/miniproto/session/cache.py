"""Client-local cache and cancellation-safe reconciliation for session storage."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable, Mapping, Set
from typing import Any

from miniproto.errors import SessionStorageError
from miniproto.session.models import SessionRecord, session_record_from_mapping
from miniproto.session.storage import (
    _SESSION_RECORD_KEYS,
    EncryptedSQLiteSessionStorage,
    InMemorySessionStorage,
    SessionPayload,
    SessionStorage,
    _PeerDomain,
    _PeerProjection,
    _PreparedRecord,
    _record_domains,
    _Snapshot,
    _snapshot,
    deserialize_session_data,
    serialize_session_data,
)


def _copy_normalized(value: Any) -> Any:
    """Copy containers in a normalized session, sharing immutable scalars, byte strings and timestamps.

    Args:
        value: A value from the canonical session decoder.
    """
    if type(value) is dict:
        copy = value.copy()
        for key, item in value.items():
            if type(item) is dict or type(item) is list:
                copy[key] = _copy_normalized(item)
        return copy
    if type(value) is list:
        return [_copy_normalized(item) if type(item) is dict or type(item) is list else item for item in value]
    return value


async def _load_without_peers(storage: SessionStorage) -> Mapping[str, Any] | None:
    """Read a detached snapshot for internal operations that do not consume peers.

    Args:
        storage: Client cache or public backend with the standard full-read contract.
    """
    if isinstance(storage, _CachedSessionStorage):
        return await storage._load_without_peers()
    return await storage.load()


class _CachedSessionStorage:
    """Cancellation-safe, in-process cache around a session storage backend.

    Args:
        storage: Underlying session backend whose payloads and revision counters are cached.
    """

    def __init__(self, storage: SessionStorage) -> None:
        """Wrap ``storage`` and seed revision metadata from it.

        Args:
            storage: Open backend to serialize, cache and close on this wrapper's behalf.
        """
        self._storage = storage
        self._canonical_backend = type(storage) in (InMemorySessionStorage, EncryptedSQLiteSessionStorage)
        self._cached: Mapping[str, Any] | None = None
        self._deferred_metadata: bytes | None = None
        self._peers: _PeerDomain | None = None
        self._decoded_peers: list[Any] | None = None
        self._external_peer_changes = 0
        self._external_auth_changes = 0
        self._loaded = False
        self._lock = asyncio.Lock()
        self._closed = False
        self._revisions = dict(storage.domain_revisions())

    async def _ensure_loaded(self) -> None:
        """Read a single consistent backend snapshot before serving callers under the cache lock."""
        self._ensure_open()
        if self._loaded:
            return
        backend = self._storage
        if type(backend) is InMemorySessionStorage or type(backend) is EncryptedSQLiteSessionStorage:
            await _complete_storage_operation(backend._read(defer_peers=True), self._reconcile_read)
        else:
            await _complete_storage_operation(backend.load(), self._reconcile)

    def _materialize_metadata(self) -> None:
        """Decode projected metadata only when a consumer actually reads it under the cache lock."""
        if self._deferred_metadata is not None:
            assert self._cached is not None
            self._cached = {**self._cached, **deserialize_session_data(self._deferred_metadata)}
            self._deferred_metadata = None

    async def load(self) -> Mapping[str, Any] | None:
        """Load and return an isolated cached session payload."""
        async with self._lock:
            await self._ensure_loaded()
            self._materialize_metadata()
            if self._peers is None or self._cached is None:
                return _copy_normalized(self._cached)
            if self._decoded_peers is None:
                self._decoded_peers = self._peers.decode()["peers"]
            return _copy_normalized({**self._cached, "peers": self._decoded_peers})

    async def _load_without_peers(self) -> Mapping[str, Any] | None:
        """Return a detached snapshot of the non-peer fields for internal reads."""
        async with self._lock:
            await self._ensure_loaded()
            self._materialize_metadata()
            if self._cached is not None and "peers" in self._cached and self._cached.keys() == _SESSION_RECORD_KEYS:
                return {key: _copy_normalized(value) for key, value in self._cached.items() if key != "peers"}
            return _copy_normalized(self._cached)

    async def _load_with_peers(self, peer_keys: Set[tuple[str, int]]) -> Mapping[str, Any] | None:
        """Read the login and matching peers, returning a complete snapshot for irregular sessions.

        Args:
            peer_keys: Exact kind and ID pairs required by the reader.
        """
        async with self._lock:
            await self._ensure_loaded()
            if self._peers is None or self._cached is None:
                return _copy_normalized(self._cached)
            selected = self._peers.select(peer_keys)
            if selected is None:
                self._materialize_metadata()
                return {**_copy_normalized(self._cached), **self._peers.decode()}
            login = {
                key: _copy_normalized(self._cached[key])
                for key in ("version", "dc_id", "auth_key", "dc_options", "user")
            }
            login["peers"] = selected
            return login

    async def _load_peer_record(self, default_dc_id: int) -> SessionRecord:
        """Load a session for private peer indexes, keeping nested raw data private.

        Args:
            default_dc_id: Fallback data center for legacy or absent sessions.
        """
        from miniproto.invoke import load_session_record

        if type(self) is not _CachedSessionStorage or not self._canonical_backend:
            return load_session_record(await self.load(), default_dc_id)
        async with self._lock:
            await self._ensure_loaded()
            self._materialize_metadata()
            if self._peers is None or self._cached is None:
                return load_session_record(_copy_normalized(self._cached), default_dc_id)
            data = _copy_normalized(self._cached)
            data["peers"] = (
                _copy_normalized(self._decoded_peers)
                if self._decoded_peers is not None
                else self._peers.decode()["peers"]
            )
            return load_session_record(data, default_dc_id)

    async def save(self, data: SessionPayload) -> None:
        """Persist ``data`` and reconcile the cache only after completion.

        Args:
            data: Session payload to commit through the underlying backend.
        """
        async with self._lock:
            self._ensure_open()
            backend = self._storage
            if isinstance(data, SessionRecord) and (
                type(backend) is InMemorySessionStorage or type(backend) is EncryptedSQLiteSessionStorage
            ):
                domains = _record_domains(data, validate=True)
                fields, peers = _snapshot(domains, defer_peers=True)
                prepared = _PreparedRecord(domains, _PeerProjection(self._peers, None, committed=peers))
                await _complete_storage_operation(
                    backend._save(prepared), lambda _result: self._reconcile(fields, peers)
                )
                return
            snapshot = deserialize_session_data(serialize_session_data(data))
            replacement = session_record_from_mapping(snapshot) if isinstance(data, SessionRecord) else snapshot
            await _complete_storage_operation(
                self._storage.save(replacement), lambda _result: self._reconcile(snapshot)
            )

    async def mutate(
        self, transform: Callable[[Mapping[str, Any] | None], SessionPayload | None]
    ) -> Mapping[str, Any] | None:
        """Apply ``transform`` atomically and return an isolated committed payload.

        Args:
            transform: Callback receiving current payload or ``None`` and returning the replacement payload or ``None``.
        """
        async with self._lock:
            self._ensure_open()
            await _complete_storage_operation(self._storage.mutate(transform), self._reconcile)
            return _copy_normalized(self._cached)

    async def _commit_update(
        self,
        transform: Callable[[Mapping[str, Any] | None], SessionRecord],
        *,
        preserve_peers: bool,
        peer_keys: Set[tuple[str, int]] | None = None,
    ) -> bool:
        """Commit a private record edit without constructing a discarded public snapshot.

        Args:
            transform: Synchronous mutation of the current isolated storage payload.
            preserve_peers: Skip rewriting the peer domain when the mutation changes only the update cursor.
            peer_keys: Optional set of all identities the transform may read or replace.

        Returns:
            True when the transform received only the requested peers, False when it received a full or peer-free record.
        """
        async with self._lock:
            self._ensure_open()
            backend = self._storage
            if preserve_peers and peer_keys is not None:
                raise ValueError("preserved peers cannot be edited in the same mutation")
            if (preserve_peers or peer_keys is not None) and (
                type(backend) is InMemorySessionStorage or type(backend) is EncryptedSQLiteSessionStorage
            ):
                projection = _PeerProjection(
                    self._peers,
                    frozenset(peer_keys) if peer_keys is not None else None,
                    prior_fields=self._cached if type(backend) is EncryptedSQLiteSessionStorage else None,
                )
                await _complete_storage_operation(
                    backend._mutate(transform, preserve_peers=preserve_peers, projection=projection),
                    lambda data: self._reconcile_update(data, projection),
                )
                return projection.committed is not None and peer_keys is not None
            await _complete_storage_operation(backend.mutate(transform), self._reconcile)
            return False

    def _reconcile_read(self, snapshot: _Snapshot) -> None:
        """Cache detached non-peer fields and defer expanding the peer array until requested.

        Args:
            snapshot: Non-peer fields and optional indexed peer domain from the same transaction.
        """
        self._reconcile(*snapshot)

    def _reconcile_update(self, data: Mapping[str, Any] | None, projection: _PeerProjection) -> None:
        """Publish the new peer index only after a worker transaction commits successfully.

        Args:
            data: Committed fields returned by the worker.
            projection: Prior and committed peer domains for this transaction.
        """
        if type(self._storage) is EncryptedSQLiteSessionStorage:
            # SQLite revisions are instance-local, so account for edits by other database handles
            self._external_peer_changes += int(projection.external)
            self._external_auth_changes += int(projection.external_auth)
        self._reconcile(data, projection.committed)
        self._deferred_metadata = projection.metadata

    def domain_revisions(self) -> Mapping[str, int]:
        """Return a copy of the most recently reconciled storage revisions."""
        return dict(self._revisions)

    def _peer_revisions(self) -> tuple[int, int]:
        """Return the two revision counters used to validate client peer indexes."""
        return self._revisions.get("auth", 0), self._revisions.get("peers", 0)

    async def clear(self) -> None:
        """Clear the backend and reset this cache."""
        async with self._lock:
            self._ensure_open()
            await _complete_storage_operation(self._storage.clear(), lambda _result: self._reconcile(None))

    async def close(self) -> None:
        """Close the backend once and release cached snapshots and indexes."""
        async with self._lock:
            if self._closed:
                return
            await _complete_storage_operation(self._storage.close(), lambda _result: self._mark_closed())

    def _mark_closed(self) -> None:
        """Release retained session data after successful closure, including a cancelled close that finished."""
        self._closed = True
        self._cached = None
        self._deferred_metadata = None
        self._decoded_peers = None
        self._peers = None

    def _reconcile(self, data: Mapping[str, Any] | None, peers: _PeerDomain | None = None) -> None:
        """Replace cached data and revision metadata after a completed backend operation.

        Args:
            data: Newly loaded, saved, mutated or cleared backend payload.
            peers: Serialized domain accompanying a partial backend snapshot.
        """
        self._deferred_metadata = None
        if peers is not self._peers:
            self._decoded_peers = None
        self._peers = peers
        self._cached = (
            data if self._canonical_backend or data is None else deserialize_session_data(serialize_session_data(data))
        )
        self._loaded = True
        self._revisions = dict(self._storage.domain_revisions())
        if self._external_peer_changes:
            self._revisions["peers"] += self._external_peer_changes
        if self._external_auth_changes:
            self._revisions["auth"] += self._external_auth_changes

    def _ensure_open(self) -> None:
        """Raise when a caller attempts work after storage closure."""
        if self._closed:
            raise SessionStorageError("session storage is closed")


async def _complete_storage_operation[StorageResultT](
    operation: Awaitable[StorageResultT], reconcile: Callable[[StorageResultT], None]
) -> StorageResultT:
    """Finish an operation despite cancellation, reconcile it, then re-raise cancellation.

    Args:
        operation: Awaitable storage action that must reach a terminal result before cache reconciliation.
        reconcile: Callback receiving the successful operation result before deferred cancellation is re-raised.
    """
    pending = asyncio.ensure_future(operation)
    cancellation: asyncio.CancelledError | None = None
    while not pending.done():
        try:
            await asyncio.wait((pending,))
        except asyncio.CancelledError as exc:
            if cancellation is None:
                cancellation = exc
    try:
        result = pending.result()
    except BaseException:
        if cancellation is not None:
            raise cancellation from None
        raise
    reconcile(result)
    if cancellation is not None:
        raise cancellation
    return result
