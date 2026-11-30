"""Client-local cache and cancellation-safe reconciliation for session storage."""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable, Mapping
from typing import Any

from miniproto.errors import SessionStorageError
from miniproto.session.models import SessionRecord, session_record_from_mapping
from miniproto.session.storage import (
    EncryptedSQLiteSessionStorage,
    InMemorySessionStorage,
    SessionPayload,
    SessionStorage,
    deserialize_session_data,
    serialize_session_data,
)


def _copy_normalized(value: Any) -> Any:
    """Copy containers in a normalized session, sharing immutable scalars, byte strings and timestamps.

    Args:
        value: A value from the canonical session decoder.
    """
    if type(value) is dict:
        return {key: _copy_normalized(item) for key, item in value.items()}
    if type(value) is list:
        return [_copy_normalized(item) for item in value]
    return value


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
        self._loaded = False
        self._lock = asyncio.Lock()
        self._closed = False
        self._revisions = dict(storage.domain_revisions())

    async def load(self) -> Mapping[str, Any] | None:
        """Load and return an isolated cached session payload."""
        async with self._lock:
            self._ensure_open()
            if not self._loaded:
                await _complete_storage_operation(self._storage.load(), self._reconcile)
            return _copy_normalized(self._cached)

    async def save(self, data: SessionPayload) -> None:
        """Persist ``data`` and reconcile the cache only after completion.

        Args:
            data: Session payload to commit through the underlying backend.
        """
        async with self._lock:
            self._ensure_open()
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

    def domain_revisions(self) -> Mapping[str, int]:
        """Return a copy of the most recently reconciled storage revisions."""
        return dict(self._revisions)

    async def clear(self) -> None:
        """Clear the backend and reset this cache."""
        async with self._lock:
            self._ensure_open()
            await _complete_storage_operation(self._storage.clear(), lambda _result: self._reconcile(None))

    async def close(self) -> None:
        """Close the backend once; subsequent storage operations fail."""
        async with self._lock:
            if self._closed:
                return
            await _complete_storage_operation(self._storage.close(), lambda _result: setattr(self, "_closed", True))

    def _reconcile(self, data: Mapping[str, Any] | None) -> None:
        """Replace cached data and revision metadata after a completed backend operation.

        Args:
            data: Newly loaded, saved, mutated or cleared backend payload.
        """
        self._cached = (
            data if self._canonical_backend or data is None else deserialize_session_data(serialize_session_data(data))
        )
        self._loaded = True
        self._revisions = dict(self._storage.domain_revisions())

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
