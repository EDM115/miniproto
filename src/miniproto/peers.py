"""Resolve, normalize and persist Telegram peers with revision-aware indexes."""

from __future__ import annotations

import asyncio
import inspect
import time
from bisect import insort
from collections.abc import Awaitable, Callable, Iterable, Mapping
from dataclasses import dataclass, field, replace
from datetime import UTC, datetime, timedelta
from functools import lru_cache
from operator import attrgetter
from typing import Any, Protocol, cast

from miniproto.config import ClientConfig
from miniproto.errors import NotFound, RpcError, Unauthorized, classify_rpc_error
from miniproto.invoke import load_session_record
from miniproto.raw import functions, types
from miniproto.raw.base import TLConstructor
from miniproto.session.cache import _CachedSessionStorage
from miniproto.session.models import AuthKey, PeerCacheEntry, SessionRecord, UserIdentity
from miniproto.session.peer_aliases import normalize_username as _normalize_username
from miniproto.session.peer_aliases import parse_peer_link
from miniproto.session.peer_merge import (
    PeerEntryMapMerge,
    PeerKey,
    merge_peer_entries,
    merge_peer_entry_map_with_metadata,
)
from miniproto.session.storage import SessionStorage
from miniproto.types import Peer, PeerKind, User

USERNAME_CACHE_TTL = timedelta(hours=24)
_INTERNAL_USER_IDS = frozenset((777000, 1271266957, 1087968824, 136817688, 5434988373))
_CHANNEL_OFFSET = 1_000_000_000_000
_MAX_USER_ID = 0xFFFFFFFFFF
_MAX_CHANNEL_ID = 997_852_516_352
_MIN_MONOFORUM_ID = 1_002_147_483_649
_MAX_MONOFORUM_ID = 3_000_000_000_000


class PeerInvoker(Protocol):
    """Callable capable of executing a raw Telegram request synchronously or asynchronously."""

    def __call__(self, raw_request: object, /) -> Awaitable[object] | object:
        """Execute ``raw_request`` and return its direct or awaitable result.

        Args:
            raw_request: Raw Telegram function object to invoke.
        """
        ...


@dataclass(frozen=True, slots=True)
class _PeerLogin:
    """Authorization that issued a peer lookup, including same-account reauthorizations.

    Attributes:
        account_id: Authorized user ID at dispatch, if already available.
        auth_key: Session authorization key at dispatch.
        generation: Client-local login generation at dispatch.
        peers_observed: Whether the update manager already committed this request's peers.
    """

    account_id: int | None
    auth_key: AuthKey | None
    generation: int
    peers_observed: bool = False

    def verify(self, user: UserIdentity | None, auth_key: AuthKey | None, generation: int) -> None:
        """Reject a result from an earlier login, including reauthorization of the same account.

        Args:
            user: Current account identity.
            auth_key: Current authorization key.
            generation: Current client-local login generation.
        """
        current_id = user.id if user is not None else None
        if (
            generation != self.generation
            or self.account_id != current_id
            or (self.auth_key is not None and (auth_key is None or auth_key.key != self.auth_key.key))
        ):
            raise Unauthorized("login changed while resolving a peer")


@dataclass(slots=True, eq=False)
class _IndexedPeer:
    """Small lookup projection shared by numeric, username and phone indexes.

    Attributes:
        peer: Reusable immutable public peer without message-specific context.
        order: Stable canonical position for conflicting aliases.
        usernames: Verified aliases sharing one timestamp, or individual alias times after partial observations.
        observed_at: Shared observation time when all aliases were confirmed at once.
        phone: Normalized phone digits, if available.
    """

    peer: Peer
    order: int
    usernames: tuple[str, ...] | Mapping[str, datetime]
    observed_at: datetime | None
    phone: str | None


_Owners = _IndexedPeer | list[_IndexedPeer]


@dataclass(slots=True)
class _PeerIndexBundle:
    """Private peer projections and their stable insertion ordering.

    Attributes:
        cached_user: Optional durable authenticated identity.
        auth_key: Current authorization key used to detect login changes across requests.
        by_kind: Canonical owners indexed by peer kind and numeric ID.
        owners_by_username: Owners grouped by normalized username.
        owners_by_phone: Owners grouped by normalized digits.
        routes: Extra metadata by order for minimal peers and linked monoforums.
        next_order: Next stable order value for appended entries.
    """

    cached_user: UserIdentity | None = None
    auth_key: AuthKey | None = None
    by_kind: dict[PeerKind, dict[int, _IndexedPeer]] = field(
        default_factory=lambda: {"self": {}, "user": {}, "chat": {}, "channel": {}}
    )
    owners_by_username: dict[str, _Owners] = field(default_factory=dict)
    owners_by_phone: dict[str, _Owners] = field(default_factory=dict)
    routes: dict[int, Mapping[str, Any]] = field(default_factory=dict)
    next_order: int = 0


class PeerCache:
    """Revision-aware session peer cache with local and remote resolution paths."""

    def __init__(self, config: ClientConfig, storage: SessionStorage, invoker: PeerInvoker) -> None:
        """Bind client configuration, mutable session storage and raw invocation.

        Args:
            config: Client configuration whose DC identifies loaded session state.
            storage: Session storage supplying durable auth and peer domains.
            invoker: Raw Telegram request callable for remote peer resolution.
        """
        self._config = config
        self._storage = storage
        self._invoke = invoker
        self._pending_requests: dict[int, _PeerLogin] = {}
        self._login_generation = 0
        self._index_lock = asyncio.Lock()
        self._index_bundle = _PeerIndexBundle()
        self._loaded_auth_revision: int | None = None
        self._loaded_peers_revision: int | None = None
        self._index_rebuilds = 0
        self._canonical_tuple_visits = 0
        self._incremental_reconciliations = 0
        self._incremental_reconciliation_ns = 0

    @property
    def index_stats(self) -> Mapping[str, int]:
        """Return diagnostic rebuild and incremental-reconciliation counters."""
        return {
            "rebuilds": self._index_rebuilds,
            "canonical_tuple_visits": self._canonical_tuple_visits,
            "incremental_reconciliations": self._incremental_reconciliations,
            "incremental_reconciliation_ns": self._incremental_reconciliation_ns,
        }

    def _invalidate_login(self) -> None:
        """Detach all indexes and invalidate in-flight results even when the new login reuses a key."""
        self._login_generation += 1
        self._index_bundle = _PeerIndexBundle()
        self._loaded_auth_revision = None
        self._loaded_peers_revision = None

    async def get_me(self, *, refresh: bool = False, require_auth_key: bool = False) -> User:
        """Return the authenticated user, reading cache unless ``refresh`` is true.

        Args:
            refresh: When true, try ``users.getUsers(inputUserSelf)`` first. If the result contains no concrete user, return a cached identity when one exists, otherwise raise ``Unauthorized``.
            require_auth_key: Require a session authorization key before reading an identity or contacting Telegram.

        Raises:
            Unauthorized: If a required authorization key is absent or neither Telegram nor the cache provides a concrete user.
        """
        async with self._index_lock:
            await self._ensure_identity_locked()
            if require_auth_key and self._index_bundle.auth_key is None:
                raise Unauthorized("get_me requires an authorized session")
            if not refresh and self._index_bundle.cached_user is not None:
                return _user_from_identity(self._index_bundle.cached_user)
        result, login = await self._invoke_raw(functions.UsersGetUsers(id=(types.InputUserSelf(),)))
        users = result if isinstance(result, tuple) else ()
        raw_user = next((item for item in users if isinstance(item, types.User) and not item.min), None)
        if raw_user is None:
            async with self._index_lock:
                await self._ensure_identity_locked()
                if self._index_bundle.cached_user is not None and (
                    not require_auth_key or self._index_bundle.auth_key is not None
                ):
                    return _user_from_identity(self._index_bundle.cached_user)
            raise Unauthorized("users.getUsers(inputUserSelf) returned no self user")
        user = _user_from_raw_user(raw_user, force_self=True)
        await self._save_entries(
            (_entry_from_user(raw_user, force_self=True),), user=_identity_from_user(user), login=login
        )
        return user

    async def resolve_peer(self, peer: Peer | str | int) -> Peer:
        """Resolve a peer object, numeric ID, phone number, self alias or username.

        Numeric IDs use cached peers first. Minimal users and channels can be addressed through the message in which they appeared. User accounts can fetch Telegram's internal users directly or seed from up to 100 dialogs including pinned chats. Bots can use a zero access hash for a known peer kind and never request dialogs. Usernames call Telegram when no fresh usable entry exists in the 24-hour cache. Phone references beginning with ``+`` use cached data only.

        Positive IDs shared by several kinds prefer self, user, chat, then channel. Negative chat IDs use ``-id``, channel and monoforum IDs use ``-(1_000_000_000_000 + id)``. Secret chat IDs cannot be addressed as ordinary peers.

        Public Telegram links and ``tg:resolve`` accept usernames and cached phone numbers. A ``direct`` link requires the channel's linked monoforum and never falls back to the public channel.

        A supplied ``Peer`` with an access hash or source message must belong to this login. To resolve an ID under another login, supply only its kind and ID.

        Raises:
            NotFound: If the reference is empty or unknown, or a required access hash or source message is unavailable.
            RpcError: If remote username resolution returns an unexpected result.

        Args:
            peer: Existing peer, signed/numeric ID, self alias, phone or username.

        Returns:
            The resolved peer. Numeric, phone and username paths can return an entry without an access hash. ``resolve_input_peer`` checks it before constructing an input peer.
        """
        return await self._resolve_peer(peer, photo=False)

    async def resolve_peer_photo_location(
        self, peer: Peer | str | int, photo_id: int, *, big: bool = False
    ) -> types.InputPeerPhotoFileLocation:
        """Build a profile photo location, allowing a minimal hash only inside this constructor.

        Args:
            peer: Reference accepted by :meth:`resolve_peer`.
            photo_id: Identifier from the current user or chat profile photo.
            big: Request the larger profile photo.
        """
        resolved = await self._resolve_peer(peer, photo=True)
        return types.InputPeerPhotoFileLocation(peer=input_peer_from_peer(resolved), photo_id=photo_id, big=big)

    async def _resolve_peer(self, peer: Peer | str | int, *, photo: bool) -> Peer:
        """Resolve a peer for either ordinary input or a profile photo location.

        Args:
            peer: Reference accepted by :meth:`resolve_peer`.
            photo: Allow a restricted hash for a profile photo location.
        """
        if isinstance(peer, Peer):
            return await self._resolve_public_peer(peer, photo=photo)
        if isinstance(peer, int):
            return await self._resolve_numeric_peer(peer, photo=photo)
        value = peer.strip()
        if value.startswith("+"):
            return await self._resolve_phone(value, photo=photo)
        numeric = _maybe_int(value) if value and (value[0] == "-" or value[0].isdecimal()) else None
        if numeric is not None:
            return await self._resolve_numeric_peer(numeric, photo=photo)
        if "." in value or ":" in value or "/" in value:
            username, direct = parse_peer_link(value)
            if username is None:
                raise NotFound("link does not identify a public peer or phone number")
            if username.startswith("+"):
                return await self._resolve_phone(username, photo=photo)
            if direct:
                return await self._resolve_monoforum(username, photo=photo)
        elif value.startswith("@"):
            username = value[1:].strip().casefold()
        else:
            username = value.casefold()
            if username in {"me", "self", "saved messages", "saved_messages"}:
                return (await self.get_me()).peer
        if not username:
            raise NotFound("peer reference is empty")
        return await self._resolve_username(username, photo=photo)

    async def _resolve_monoforum(self, username: str, *, photo: bool) -> Peer:
        """Address the direct-message chat linked to a broadcast channel.

        Args:
            username: Normalized username of the public channel.
            photo: Allow a restricted hash for a profile photo location.
        """
        channel = await self._resolve_username(username)
        if channel.kind == "channel":
            async with self._index_lock:
                await self._ensure_indexes_locked()
                entry = self._index_bundle.by_kind["channel"].get(channel.id)
                route = self._index_bundle.routes.get(entry.order) if entry is not None else None
                linked = route.get("linked_monoforum_id") if route is not None else None
            if type(linked) is int and _MIN_MONOFORUM_ID <= linked <= _MAX_MONOFORUM_ID:
                return await self._resolve_public_peer(Peer(id=linked, kind="channel"), photo=photo)
        raise NotFound("the username has no known direct-message chat")

    async def resolve_input_peer(self, peer: Peer | str | int) -> object:
        """Resolve a reference then return the matching MTProto ``InputPeer``.

        Raises:
            NotFound: If resolution fails or the resolved peer needs an uncached hash.

        Args:
            peer: Any reference accepted by :meth:`resolve_peer`.
        """
        return input_peer_from_peer(await self.resolve_peer(peer))

    async def remember_raw_entities(self, raw: object) -> None:
        """Extract peer-bearing raw objects and merge their cache entries durably.

        Args:
            raw: Raw Telegram object, container or sequence that may expose users/chats.
        """
        entries = _entries_from_raw(raw)
        if entries:
            await self._save_entries(entries)

    def is_resolving_peer(self, request: object) -> bool:
        """Return whether the resolver already handles this request's response.

        Args:
            request: Raw request passed to the client's invocation path.
        """
        return id(request) in self._pending_requests

    def _mark_observed(self, request: object) -> None:
        """Mark a pending resolver request whose peers were already handled by the update manager.

        Args:
            request: Original request associated with the committed update transaction.
        """
        login = self._pending_requests.get(id(request))
        if login is not None:
            self._pending_requests[id(request)] = replace(login, peers_observed=True)

    async def _resolve_public_peer(self, peer: Peer, *, photo: bool = False) -> Peer:
        """Validate or enrich a supplied peer with its required cached access hash.

        Args:
            peer: Caller-supplied public peer reference.
            photo: Allow a restricted hash for a profile photo location.
        """
        if peer.kind == "self":
            if peer.id > 0 and peer.access_hash is not None:
                return peer
            return (await self.get_me()).peer
        _validate_peer_id(peer.kind, peer.id)
        if peer.kind == "chat":
            return peer
        if peer.access_hash:
            return peer
        bundle = await self._current_indexes()
        entry = bundle.by_kind[peer.kind].get(peer.id)
        if entry is None and peer.kind == "user":
            entry = bundle.by_kind["self"].get(peer.id)
        account = bundle.cached_user
        if entry is not None:
            resolved = _peer_with_context(entry, bundle, account, photo=photo)
            if _can_address(resolved):
                return resolved
        elif account is not None and peer.kind == "user" and account.id == peer.id:
            return _user_from_identity(account).peer
        if account is not None and account.is_bot:
            return replace(peer, access_hash=0, from_message=None)
        if peer.from_message is not None:
            return replace(peer, access_hash=None) if peer.access_hash == 0 else peer
        if peer.kind == "user" and peer.id in _INTERNAL_USER_IDS:
            return await self._fetch_internal_user(peer.id)
        if entry is not None:
            await self._seed_dialog_peers()
            async with self._index_lock:
                await self._ensure_indexes_locked()
                bundle = self._index_bundle
                entry = bundle.by_kind[peer.kind].get(peer.id)
                if entry is not None:
                    resolved = _peer_with_context(entry, bundle, bundle.cached_user, photo=photo)
                    if _can_address(resolved):
                        return resolved
        raise NotFound(f"{peer.kind} access hash is not cached")

    async def _fetch_internal_user(self, user_id: int) -> Peer:
        """Fetch one of Telegram's internal users with its permitted bootstrap hash.

        Args:
            user_id: An internal Telegram user ID listed in the peer database guide.
        """
        result, login = await self._invoke_raw(
            functions.UsersGetUsers(id=(types.InputUser(user_id=user_id, access_hash=0),))
        )
        if isinstance(result, tuple):
            user = next((item for item in result if isinstance(item, types.User) and item.id == user_id), None)
            if user is not None:
                entry = _entry_from_user(user)
                await self._save_entries((entry,), login=login)
                if entry.access_hash is not None or entry.kind == "self":
                    return _peer_from_entry(entry)
        raise NotFound("users.getUsers returned no usable internal user")

    async def _resolve_numeric_peer(self, value: int, *, photo: bool = False) -> Peer:
        """Resolve numeric IDs locally, seeding dialog peers when needed.

        Unknown peers of a user account can seed dialogs again on later attempts.

        Args:
            value: Telegram numeric ID using signed chat/channel conventions.
            photo: Allow a restricted hash for a profile photo location.
        """
        if isinstance(value, bool) or value == 0 or value > _MAX_MONOFORUM_ID:
            raise NotFound("numeric peer id is outside Telegram's supported ranges")
        resolved = await self._resolve_numeric_peer_from_index(value, photo=photo)
        if resolved is not None and _can_address(resolved):
            return resolved
        account = self._index_bundle.cached_user
        if account is not None and account.is_bot:
            if resolved is not None:
                return replace(resolved, access_hash=0)
            kind, peer_id = _numeric_candidates(value)[0]
            if kind is not None:
                return Peer(id=peer_id, kind=kind, access_hash=0 if kind == "channel" else None)
            raise NotFound("uncached bot peer requires a signed chat ID or an explicit Peer kind")
        if value in _INTERNAL_USER_IDS and (resolved is None or resolved.kind == "user"):
            return await self._fetch_internal_user(value)
        await self._seed_dialog_peers()
        resolved = await self._resolve_numeric_peer_from_index(value, photo=photo)
        if resolved is not None:
            return resolved
        raise NotFound("numeric peer id is not cached")

    async def _resolve_phone(self, phone: str, *, photo: bool = False) -> Peer:
        """Resolve a normalized cached phone number without remote lookup.

        Args:
            phone: User-entered phone reference whose digits are normalized.
            photo: Allow a restricted hash for a profile photo location.
        """
        normalized = _normalize_phone(phone)
        if normalized is None:
            raise NotFound("phone peer is not cached")
        bundle = await self._current_indexes()
        owners = bundle.owners_by_phone.get(normalized)
        if owners is not None:
            entry = owners[0] if isinstance(owners, list) else owners
            return _peer_with_context(entry, bundle, bundle.cached_user, photo=photo)
        account = bundle.cached_user
        if account is not None and _normalize_phone(account.phone) == normalized:
            return _user_from_identity(account).peer
        raise NotFound("phone peer is not cached")

    async def _resolve_username(self, username: str, *, photo: bool = False) -> Peer:
        """Resolve a fresh cached username or fetch and persist Telegram's answer.

        Args:
            username: Already normalized username without URL or ``@`` syntax.
            photo: Allow a restricted hash for a profile photo location.
        """
        bundle = await self._current_indexes()
        owners = bundle.owners_by_username.get(username)
        if owners is not None:
            now = datetime.now(UTC)
            for entry in owners if isinstance(owners, list) else (owners,):
                observed = entry.observed_at if isinstance(entry.usernames, tuple) else entry.usernames[username]
                if observed is not None and observed <= now and now - observed <= USERNAME_CACHE_TTL:
                    resolved = _peer_with_context(entry, bundle, bundle.cached_user, photo=photo)
                    if _can_address(resolved):
                        return resolved
                    break
        result, login = await self._invoke_raw(functions.ContactsResolveUsername(username=username))
        if not isinstance(result, types.ContactsResolvedPeer):
            raise RpcError("contacts.resolveUsername returned an unexpected result", request="contacts.resolveUsername")
        entries = _entries_from_raw(result)
        await self._save_entries(entries, login=login)
        resolved = _peer_from_raw_peer(result.peer, entries)
        if resolved is None:
            raise NotFound("resolved username did not include a usable peer")
        if not _can_address(resolved):
            async with self._index_lock:
                await self._ensure_indexes_locked()
                bundle = self._index_bundle
                entry = bundle.by_kind[resolved.kind].get(resolved.id)
                if entry is not None:
                    return _peer_with_context(entry, bundle, bundle.cached_user, photo=photo)
                if bundle.cached_user is not None and bundle.cached_user.is_bot:
                    return replace(resolved, access_hash=0)
        return resolved

    async def _seed_dialog_peers(self, *, limit: int = 100) -> None:
        """Populate cache entries from the first ``limit`` dialogs.

        Args:
            limit: Maximum dialog entries requested from Telegram.
        """
        result, login = await self._invoke_raw(
            functions.MessagesGetDialogs(
                offset_date=0, offset_id=0, offset_peer=types.InputPeerEmpty(), limit=limit, hash=0
            )
        )
        if login.peers_observed:
            async with self._index_lock:
                await self._ensure_identity_locked()
                login.verify(self._index_bundle.cached_user, self._index_bundle.auth_key, self._login_generation)
            return
        entries = _entries_from_raw(result)
        if entries:
            await self._save_entries(entries, login=login)

    async def _invoke_raw(self, request: object) -> tuple[object, _PeerLogin]:
        """Pair a result with its originating login and translate RPC failures.

        Args:
            request: Raw Telegram function object passed to the configured invoker.
        """
        async with self._index_lock:
            await self._ensure_identity_locked()
            account = self._index_bundle.cached_user
            login = _PeerLogin(
                account.id if account is not None else None, self._index_bundle.auth_key, self._login_generation
            )
        self._pending_requests[id(request)] = login
        try:
            result = self._invoke(request)
            result = await result if inspect.isawaitable(result) else result
        except RpcError as exc:
            classified = classify_rpc_error(exc)
            if classified is exc:
                raise
            raise classified from exc
        finally:
            login = self._pending_requests.pop(id(request))
        if login.generation != self._login_generation:
            raise Unauthorized("login changed while resolving a peer")
        return result, login

    async def _save_entries(
        self, entries: Iterable[PeerCacheEntry], *, user: UserIdentity | None = None, login: _PeerLogin | None = None
    ) -> None:
        """Merge entries atomically and incrementally reconcile compatible indexes.

        Args:
            entries: Newly observed peer cache entries to merge.
            user: Optional authoritative authenticated identity to persist.
            login: Optional originating login of an in-flight lookup.
        """
        incoming = tuple(entries)
        if not incoming and user is None:
            return
        generation = login.generation if login is not None else self._login_generation
        async with self._index_lock:
            # A passive observation does not need to materialize the full client index before its first read
            reconcile = self._loaded_peers_revision is not None or not isinstance(self._storage, _CachedSessionStorage)
            if reconcile:
                await self._ensure_indexes_locked()
            base_revisions = self._relevant_revisions()
            transformed_record: SessionRecord | None = None
            transformed_entries: dict[PeerKey, PeerCacheEntry] = {}
            transformed_merge: PeerEntryMapMerge | None = None
            own_peers_changed = False
            own_auth_changed = False

            def merge(payload: Mapping[str, Any] | None) -> SessionRecord:
                """Apply this save's peer and identity merge inside storage mutation.

                Args:
                    payload: Current decoded session mapping supplied by storage.
                """
                nonlocal transformed_record, transformed_entries, transformed_merge
                nonlocal own_peers_changed, own_auth_changed
                if generation != self._login_generation:
                    raise Unauthorized("login changed while resolving a peer")
                record = load_session_record(payload, self._config.dc_id)
                if login is not None:
                    login.verify(record.user, record.auth_key, self._login_generation)
                    if user is not None and record.user is not None and user.id != record.user.id:
                        raise Unauthorized("self user does not match the current login")
                transformed_merge = merge_peer_entry_map_with_metadata(record.peers, incoming)
                transformed_entries = transformed_merge.entries
                peers = tuple(transformed_entries.values())
                identity = user or _identity_updated_from_entries(record.user, incoming)
                transformed_record = replace(record, peers=peers, user=identity)
                own_peers_changed = peers != record.peers
                own_auth_changed = identity != record.user
                return transformed_record

            try:
                if isinstance(self._storage, _CachedSessionStorage):
                    keys = {(entry.kind, entry.id) for entry in incoming}
                    # A self observation can promote a user and a user observation can update an existing self
                    keys.update(
                        ("user" if kind == "self" else "self", peer_id)
                        for kind, peer_id in tuple(keys)
                        if kind in {"user", "self"}
                    )
                    await self._storage._commit_update(merge, preserve_peers=False, peer_keys=keys)
                else:
                    await self._storage.mutate(merge)
            except asyncio.CancelledError:
                self._loaded_auth_revision = None
                self._loaded_peers_revision = None
                raise
            if generation != self._login_generation:
                raise Unauthorized("login changed while resolving a peer")
            if not reconcile:
                self._loaded_auth_revision = None
                return
            post_revisions = self._relevant_revisions()
            attributable = post_revisions == (
                base_revisions[0] + int(own_auth_changed),
                base_revisions[1] + int(own_peers_changed),
            )
            if not attributable or transformed_record is None or transformed_merge is None:
                # The transform may have seen only a projection or a different writer may have committed since
                self._loaded_auth_revision = self._loaded_peers_revision = None
                await self._ensure_indexes_locked()
                if generation != self._login_generation:
                    raise Unauthorized("login changed while resolving a peer")
                return
            if own_peers_changed:
                reconciliation_started = time.perf_counter_ns()
                for key in transformed_merge.affected_keys:
                    if key not in transformed_entries:
                        self._replace_index_entry_locked(key, None)
                for key in transformed_merge.appended_keys:
                    if key[1] in self._index_bundle.by_kind[key[0]]:
                        self._replace_index_entry_locked(key, None)
                for key in transformed_merge.canonical_affected_keys:
                    self._replace_index_entry_locked(key, transformed_entries[key])
                self._incremental_reconciliations += 1
                self._incremental_reconciliation_ns += time.perf_counter_ns() - reconciliation_started
            if own_auth_changed:
                self._index_bundle.cached_user = transformed_record.user
            self._loaded_auth_revision, self._loaded_peers_revision = post_revisions

    async def _resolve_numeric_peer_from_index(self, value: int, *, photo: bool = False) -> Peer | None:
        """Resolve an external numeric ID from the current canonical indexes.

        Args:
            value: Telegram numeric ID using signed chat/channel conventions.
            photo: Allow a restricted hash for a profile photo location.
        """
        bundle = await self._current_indexes()
        by_kind = bundle.by_kind
        if value < 0:
            preferred_kind, peer_id = _numeric_candidates(value)[0]
            entry = by_kind[cast("PeerKind", preferred_kind)].get(peer_id)
        else:
            entry = (
                by_kind["self"].get(value)
                or by_kind["user"].get(value)
                or by_kind["chat"].get(value)
                or by_kind["channel"].get(value)
            )
            if entry is None and bundle.cached_user is not None and bundle.cached_user.id == value:
                return _user_from_identity(bundle.cached_user).peer
        if entry is None:
            return None
        return _peer_with_context(entry, bundle, bundle.cached_user, photo=photo)

    async def _current_indexes(self) -> _PeerIndexBundle:
        """Read a warm bundle without suspending, or wait for an in-progress writer and recheck revisions."""
        if not self._index_lock.locked() and self._relevant_revisions() == (
            self._loaded_auth_revision,
            self._loaded_peers_revision,
        ):
            return self._index_bundle
        async with self._index_lock:
            await self._ensure_indexes_locked()
            return self._index_bundle

    async def _ensure_identity_locked(self) -> None:
        """Read an authenticated identity without decoding the client peer domain on a cold lookup."""
        if not isinstance(self._storage, _CachedSessionStorage):
            await self._ensure_indexes_locked()
            return
        while True:
            revision = self._storage._peer_revisions()[0]
            if revision == self._loaded_auth_revision:
                return
            generation = self._login_generation
            payload = await self._storage._load_without_peers()
            if generation != self._login_generation or revision != self._storage._peer_revisions()[0]:
                continue
            record = load_session_record(payload, self._config.dc_id)
            self._index_bundle = _PeerIndexBundle(record.user, record.auth_key)
            self._loaded_auth_revision = revision
            self._loaded_peers_revision = None
            return

    async def _ensure_indexes_locked(self) -> None:
        """Rebuild indexes only from a stable pair of storage domain revisions."""
        while True:
            revisions_before = self._relevant_revisions()
            if revisions_before == (self._loaded_auth_revision, self._loaded_peers_revision):
                return
            generation = self._login_generation
            if isinstance(self._storage, _CachedSessionStorage):
                record = await self._storage._load_peer_record(self._config.dc_id)
            else:
                record = load_session_record(await self._storage.load(), self._config.dc_id)
            revisions_after = self._relevant_revisions()
            if generation != self._login_generation or revisions_before != revisions_after:
                continue
            self._publish_rebuild_locked(record, revisions_after)
            return

    def _publish_rebuild_locked(self, record: SessionRecord, revisions: tuple[int, int]) -> None:
        """Replace locked indexes from a stable record and record the rebuild.

        Args:
            record: Stable decoded session record to index.
            revisions: Stable auth and peer domain revisions associated with it.
        """
        self._index_bundle = _build_index_bundle(record, self._record_canonical_visit)
        self._loaded_auth_revision, self._loaded_peers_revision = revisions
        self._index_rebuilds += 1

    def _record_canonical_visit(self) -> None:
        """Increment the instrumentation counter for canonical-entry scans."""
        self._canonical_tuple_visits += 1

    def _relevant_revisions(self) -> tuple[int, int]:
        """Return the storage revisions that can invalidate peer indexes."""
        if isinstance(self._storage, _CachedSessionStorage):
            return self._storage._peer_revisions()
        revisions = self._storage.domain_revisions()
        return int(revisions.get("auth", 0)), int(revisions.get("peers", 0))

    def _replace_index_entry_locked(self, key: PeerKey, replacement: PeerCacheEntry | None) -> None:
        """Remove or replace one canonical entry across every locked secondary index.

        Args:
            key: Canonical kind-and-ID key to replace or remove.
            replacement: New entry or None to remove the existing entry.
        """
        bundle = self._index_bundle
        kind, peer_id = key
        current = bundle.by_kind[kind].pop(peer_id, None)
        if current is not None:
            bundle.routes.pop(current.order, None)
            for username in current.usernames:
                _remove_owner(bundle.owners_by_username, username, current)
            if current.phone is not None:
                _remove_owner(bundle.owners_by_phone, current.phone, current)
        if replacement is not None:
            order = current.order if current is not None else bundle.next_order
            if current is None:
                bundle.next_order += 1
            _index_entry(bundle, replacement, order)


def _index_entry(bundle: _PeerIndexBundle, entry: PeerCacheEntry, order: int) -> None:
    """Index the lookup fields of a peer, leaving profile data in session storage.

    Args:
        bundle: Indexes receiving this projection.
        entry: Canonical peer record to index.
        order: Stable position in the canonical record.
    """
    raw = entry.raw
    if raw is not None and (
        "linked_monoforum_id" in raw or "_miniproto_from_message" in raw or "_miniproto_min_access_hash" in raw
    ):
        bundle.routes[order] = {
            key: raw[key]
            for key in ("linked_monoforum_id", "_miniproto_from_message", "_miniproto_min_access_hash")
            if key in raw
        }
    # PeerCacheEntry already normalized and filtered these timestamps against its own aliases
    verified = entry.username_observed_at
    names: tuple[str, ...] | Mapping[str, datetime] = ()
    observed_at = None
    if verified:
        dates = iter(verified.values())
        observed_at = next(dates)
        for date in dates:
            if date != observed_at:
                names = verified
                observed_at = None
                break
        else:
            names = tuple(verified)
    indexed = _IndexedPeer(_peer_from_entry(entry), order, names, observed_at, _normalize_phone(entry.phone))
    bundle.by_kind[entry.kind][entry.id] = indexed
    for username in names:
        _add_owner(bundle.owners_by_username, username, indexed)
    if indexed.phone is not None:
        _add_owner(bundle.owners_by_phone, indexed.phone, indexed)


def _build_index_bundle(record: SessionRecord, visit: Callable[[], None]) -> _PeerIndexBundle:
    """Build numeric, username and phone indexes in record order.

    Args:
        record: Session record whose cached peers are indexed.
        visit: Instrumentation callback invoked for each canonical peer entry.
    """
    bundle = _PeerIndexBundle(record.user, record.auth_key, next_order=len(record.peers))
    by_kind = bundle.by_kind
    for order, entry in enumerate(record.peers):
        visit()
        if (
            entry.id in by_kind[entry.kind]
            or (entry.kind == "user" and entry.id in by_kind["self"])
            or (entry.kind == "self" and entry.id in by_kind["user"])
        ):
            canonical = merge_peer_entries(record.peers, ())
            return _build_index_bundle(replace(record, peers=canonical), visit)
        _index_entry(bundle, entry, order)
    return bundle


def _add_owner(index: dict[str, _Owners], value: str, owner: _IndexedPeer) -> None:
    """Keep single owners inline and maintain canonical ordering for conflicts.

    Args:
        index: Secondary index to update.
        value: Normalized username or normalized phone value.
        owner: New projection to insert.
    """
    current = index.get(value)
    if current is None:
        index[value] = owner
    elif isinstance(current, list):
        if current[-1].order < owner.order:
            current.append(owner)
        else:
            insort(current, owner, key=attrgetter("order"))
    else:
        index[value] = [current, owner] if current.order < owner.order else [owner, current]


def _remove_owner(index: dict[str, _Owners], value: str, owner: _IndexedPeer) -> None:
    """Remove one owner and compact the index representation when possible.

    Args:
        index: Secondary index to update.
        value: Indexed username or phone whose owner is being removed.
        owner: Existing projection being replaced or removed.
    """
    current = index[value]
    if isinstance(current, list):
        current.remove(owner)
        if len(current) == 1:
            index[value] = current[0]
    else:
        del index[value]


def _can_address(peer: Peer) -> bool:
    """Return whether a resolved peer has enough information for an input constructor.

    Args:
        peer: Candidate reference from the current session.
    """
    return peer.kind in {"self", "chat"} or peer.access_hash is not None or peer.from_message is not None


def _peer_with_context(
    entry: PeerCacheEntry | _IndexedPeer,
    entries: Mapping[PeerKey, PeerCacheEntry] | _PeerIndexBundle,
    account: UserIdentity | None,
    *,
    photo: bool = False,
) -> Peer:
    """Resolve a missing hash from the same login's indexed source peer.

    Args:
        entry: Peer being addressed.
        entries: Peers belonging to the current session.
        account: Authenticated user or bot, when known.
        photo: Allow a restricted hash for a profile photo location.
    """
    peer = entry.peer if isinstance(entry, _IndexedPeer) else _peer_from_entry(entry)
    if account is not None and peer.kind == "user" and account.id == peer.id:
        return Peer(id=account.id, kind="self", access_hash=account.access_hash)
    if peer.access_hash is not None or peer.kind in {"self", "chat"}:
        return peer
    if isinstance(entry, _IndexedPeer):
        assert isinstance(entries, _PeerIndexBundle)
        raw = entries.routes.get(entry.order)
    else:
        raw = entry.raw
    if photo and raw:
        photo_hash = raw.get("_miniproto_min_access_hash")
        if type(photo_hash) is int and photo_hash:
            return replace(peer, access_hash=photo_hash)
    if account is not None and account.is_bot:
        return replace(peer, access_hash=0)
    context = raw.get("_miniproto_from_message") if raw else None
    if not isinstance(context, list | tuple) or len(context) != 3:
        return peer
    kind, source_id, message_id = context
    if type(source_id) is not int or type(message_id) is not int or source_id <= 0 or not 0 < message_id <= 0x7FFFFFFF:
        return peer
    if kind == "chat":
        source = Peer(id=source_id, kind="chat")
    elif kind == "user" and account is not None and source_id == account.id:
        source = _user_from_identity(account).peer
    elif kind in ("user", "channel"):
        if isinstance(entries, _PeerIndexBundle):
            indexed = entries.by_kind[kind].get(source_id)
            if indexed is None and kind == "user":
                indexed = entries.by_kind["self"].get(source_id)
            if indexed is None:
                return peer
            source = indexed.peer
        else:
            source_entry = entries.get((kind, source_id))
            if source_entry is None and kind == "user":
                source_entry = entries.get(("self", source_id))
            if source_entry is None:
                return peer
            source = _peer_from_entry(source_entry)
        if source.kind != "self" and not source.access_hash:
            return peer
    else:
        return peer
    return replace(peer, from_message=(source, message_id))


def _source_message(peer: Peer) -> tuple[object, int]:
    """Convert a containing peer and validate its message ID.

    Args:
        peer: Minimal user or channel carrying a source message.
    """
    if peer.from_message is None:
        raise NotFound(f"{peer.kind} access hash is not cached")
    source, message_id = peer.from_message
    if type(message_id) is not int or not 0 < message_id <= 0x7FFFFFFF:
        raise NotFound("source message id is invalid")
    return input_peer_from_peer(source), message_id


def input_peer_from_peer(peer: Peer) -> object:
    """Convert a resolved peer to its MTProto ``InputPeer`` representation.

    Self and basic chats need no hash. Users and channels need an access hash or source message.

    Raises:
        NotFound: If the peer kind is unsupported or its required hash is absent.

    Args:
        peer: Resolved public peer to convert.
    """
    if peer.kind == "self":
        return types.InputPeerSelf()
    _validate_peer_id(peer.kind, peer.id)
    if peer.kind == "chat":
        return types.InputPeerChat(chat_id=peer.id)
    if peer.access_hash is None:
        source, message_id = _source_message(peer)
        if peer.kind == "user":
            return types.InputPeerUserFromMessage(peer=source, msg_id=message_id, user_id=peer.id)
        return types.InputPeerChannelFromMessage(peer=source, msg_id=message_id, channel_id=peer.id)
    if peer.kind == "user":
        return types.InputPeerUser(user_id=peer.id, access_hash=peer.access_hash)
    if peer.kind == "channel":
        return types.InputPeerChannel(channel_id=peer.id, access_hash=peer.access_hash)
    raise NotFound(f"unsupported peer kind: {peer.kind}")


def input_user_from_peer(peer: Peer) -> object:
    """Convert self or a user with a hash or source message to MTProto ``InputUser``.

    Raises:
        NotFound: If ``peer`` is not self or an addressable user.

    Args:
        peer: Self or resolved user peer to convert.
    """
    if peer.kind == "self":
        return types.InputUserSelf()
    if peer.kind != "user":
        raise NotFound("input users require a cached user access hash")
    _validate_peer_id(peer.kind, peer.id)
    if peer.access_hash is None:
        source, message_id = _source_message(peer)
        return types.InputUserFromMessage(peer=source, msg_id=message_id, user_id=peer.id)
    return types.InputUser(user_id=peer.id, access_hash=peer.access_hash)


def input_channel_from_peer(peer: Peer) -> object:
    """Convert a channel with a hash or source message to MTProto ``InputChannel``.

    Raises:
        NotFound: If ``peer`` is not an addressable channel.

    Args:
        peer: Resolved channel peer to convert.
    """
    if peer.kind != "channel":
        raise NotFound("input channels require a cached channel access hash")
    _validate_peer_id(peer.kind, peer.id)
    if peer.access_hash is None:
        source, message_id = _source_message(peer)
        return types.InputChannelFromMessage(peer=source, msg_id=message_id, channel_id=peer.id)
    return types.InputChannel(channel_id=peer.id, access_hash=peer.access_hash)


_PEER_FIELDS = ("users", "chats", "updates", "other_updates", "update", "user", "chat")


@lru_cache(maxsize=512)
def _peer_fields(cls: type[TLConstructor]) -> tuple[str, ...] | None:
    """Identify possible peer fields once per generated type, using None for a peer constructor.

    Args:
        cls: Generated Telegram constructor class to inspect.
    """
    if getattr(cls, "RESULT_TYPE", None) in {"User", "Chat"}:
        return None
    return tuple(name for name in _PEER_FIELDS if hasattr(cls, name))


def _entries_from_raw(raw: object) -> tuple[PeerCacheEntry, ...]:
    """Collect peer observations and attach message sources before publication.

    Args:
        raw: Raw peer, container or sequence to inspect recursively.
    """
    if isinstance(raw, TLConstructor) and _peer_fields(type(raw)) == ():
        return ()
    entries: list[PeerCacheEntry] = []
    _append_raw_entries(raw, entries)
    if not entries:
        return ()
    contexts: dict[PeerKey, list[str | int] | None] = {
        (entry.kind, entry.id): None
        for entry in entries
        if entry.access_hash is None and entry.raw and entry.raw.get("_miniproto_min")
    }
    if contexts:
        _collect_message_contexts(raw, contexts)
        for entry in entries:
            if entry.access_hash is None and entry.raw and entry.raw.get("_miniproto_min"):
                context = contexts[(entry.kind, entry.id)]
                if context is not None:
                    # Only the fresh entry owns this dict, no caller or storage snapshot can see it yet
                    cast("dict[str, Any]", entry.raw)["_miniproto_from_message"] = context
    return tuple(entries)


def _append_raw_entries(raw: object, entries: list[PeerCacheEntry]) -> None:
    """Visit peer vectors and nested updates, skipping constructors that cannot contain peers.

    Args:
        raw: Raw peer, container or sequence.
        entries: Destination in observation order, including repeated observations of a peer.
    """
    if isinstance(raw, (tuple, list)):
        for item in raw:
            _append_raw_entries(item, entries)
        return
    fields = _peer_fields(type(raw)) if isinstance(raw, TLConstructor) else _PEER_FIELDS
    if fields is None:
        if isinstance(raw, types.User):
            entries.append(_entry_from_user(raw))
        elif isinstance(raw, (types.Chat, types.ChatForbidden)):
            entries.append(_entry_from_chat(raw))
        elif isinstance(raw, (types.Channel, types.ChannelForbidden)):
            entries.append(_entry_from_channel(raw))
        elif isinstance(raw, (types.Community, types.CommunityForbidden)) and (entry := _entry_from_community(raw)):
            entries.append(entry)
        # Empty constructors carry no usable metadata and may even use ID zero
        return
    for attr in fields:
        value = getattr(raw, attr, None)
        if isinstance(value, (tuple, list)):
            for item in value:
                if isinstance(item, TLConstructor) and _peer_fields(type(item)) == ():
                    continue
                _append_raw_entries(item, entries)
        elif isinstance(value, TLConstructor):
            _append_raw_entries(value, entries)


def _raw_messages(raw: object) -> Iterable[types.Message | types.MessageService]:
    """Visit messages from histories, dialog lists, nested updates and difference responses.

    Args:
        raw: Message, result vector or container to inspect.
    """
    if isinstance(raw, (types.Message, types.MessageService)):
        yield raw
    elif isinstance(raw, (tuple, list)):
        for item in raw:
            yield from _raw_messages(item)
    elif isinstance(raw, types.UpdateShort):
        yield from _raw_messages(raw.update)
    else:
        message = getattr(raw, "message", None)
        if isinstance(message, (types.Message, types.MessageService)):
            yield message
        for attr in ("messages", "new_messages", "updates", "other_updates"):
            value = getattr(raw, attr, None)
            if isinstance(value, (tuple, list)):
                for item in value:
                    yield from _raw_messages(item)
            elif isinstance(value, TLConstructor):
                yield from _raw_messages(value)


def _raw_peer_key(raw: object) -> PeerKey | None:
    """Preserve the namespace of an ordinary Telegram peer identifier.

    Args:
        raw: Candidate user, basic chat or channel identifier constructor.
    """
    if isinstance(raw, types.PeerUser):
        return "user", raw.user_id
    if isinstance(raw, types.PeerChat):
        return "chat", raw.chat_id
    if isinstance(raw, types.PeerChannel):
        return "channel", raw.channel_id
    return None


def _collect_message_contexts(raw: object, contexts: dict[PeerKey, list[str | int] | None]) -> None:
    """Keep the first valid sender, forward or mention source for each requested peer.

    Args:
        raw: Telegram result containing minimal entities and source messages.
        contexts: Minimal peer keys initialized to None, filled in place as matches are found.
    """
    remaining = len(contexts)
    for message in _raw_messages(raw):
        source = _raw_peer_key(message.peer_id)
        if source is None or not 0 < message.id <= 0x7FFFFFFF:
            continue
        sender = _raw_peer_key(message.from_id)
        context: list[str | int] | None = None
        if sender is not None and sender != source and sender in contexts and contexts[sender] is None:
            context = [*source, message.id]
            contexts[sender] = context
            remaining -= 1
            if not remaining:
                return
        if not isinstance(message, types.Message):
            continue
        forward = message.fwd_from
        if isinstance(forward, types.MessageFwdHeader):
            for target in (forward.from_id, forward.saved_from_id, forward.saved_from_peer):
                key = _raw_peer_key(target)
                if key is not None and key != source and key in contexts and contexts[key] is None:
                    context = context or [*source, message.id]
                    contexts[key] = context
                    remaining -= 1
                    if not remaining:
                        return
        for entity in message.entities or ():
            if isinstance(entity, types.MessageEntityMentionName):
                key = ("user", entity.user_id)
                if key != source and key in contexts and contexts[key] is None:
                    context = context or [*source, message.id]
                    contexts[key] = context
                    remaining -= 1
                    if not remaining:
                        return


def _entry_from_user(user: types.User, *, force_self: bool = False) -> PeerCacheEntry:
    """Keep photo-only hashes separate from those suitable for ordinary input peers.

    Args:
        user: Raw Telegram user to cache.
        force_self: Mark the entry as self regardless of the raw ``self_`` flag.
    """
    usernames = _raw_usernames(user)
    primary_username = user.username or (usernames[0] if usernames else None)
    raw: dict[str, object] = {
        "is_bot": user.bot,
        "is_premium": user.premium,
        "_miniproto_complete": not user.min,
        "usernames": usernames,
    }
    first, last = user.first_name, user.last_name
    if first is not None:
        raw["first_name"] = first
    if last is not None:
        raw["last_name"] = last
    if first or last:
        raw["title"] = f"{first} {last}" if first and last else first or last
    access_hash = user.access_hash or None
    if user.min:
        raw["_miniproto_min"] = True
        # A present, empty phone field is Telegram's exception to the photo-only hash rule
        if user.phone != "" and access_hash is not None:
            raw["_miniproto_min_access_hash"] = access_hash
            access_hash = None
    return PeerCacheEntry(
        id=user.id,
        kind="self" if force_self or user.self_ else "user",
        access_hash=access_hash,
        username=primary_username,
        phone=user.phone or None,
        raw=raw,
    )


def _entry_from_chat(chat: types.Chat | types.ChatForbidden) -> PeerCacheEntry:
    """Cache a basic chat's title and, when available, participant update version.

    Args:
        chat: Raw basic or forbidden chat to cache.
    """
    raw: dict[str, object] = {"title": chat.title}
    if isinstance(chat, types.Chat):
        raw.update(_miniproto_complete=True, version=chat.version, participants_count=chat.participants_count)
    return PeerCacheEntry(id=chat.id, kind="chat", raw=raw)


def _entry_from_channel(channel: types.Channel | types.ChannelForbidden) -> PeerCacheEntry:
    """Create a channel entry, omitting inaccessible hashes from minimal objects.

    Args:
        channel: Raw channel or forbidden channel to cache.
    """
    is_min = bool(getattr(channel, "min", False))
    usernames = _raw_usernames(channel)
    raw: dict[str, object] = {"title": channel.title}
    complete = not is_min and isinstance(channel, types.Channel)
    raw["_miniproto_complete"] = complete
    if usernames or isinstance(channel, types.Channel):
        raw["usernames"] = usernames
    if isinstance(channel, types.Channel) and channel.linked_monoforum_id is not None:
        raw["linked_monoforum_id"] = channel.linked_monoforum_id
    if is_min:
        raw["_miniproto_min"] = True
        if channel.access_hash:
            raw["_miniproto_min_access_hash"] = channel.access_hash
    return PeerCacheEntry(
        id=channel.id,
        kind="channel",
        access_hash=None if is_min else channel.access_hash or None,
        username=getattr(channel, "username", None),
        raw=raw,
    )


def _entry_from_community(community: types.Community | types.CommunityForbidden) -> PeerCacheEntry | None:
    """Keep the channel-style address Telegram uses for community requests and photo renewal.

    Args:
        community: Observed community or visibility change from a chat vector.
    """
    minimal = isinstance(community, types.Community) and community.min
    forbidden = isinstance(community, types.CommunityForbidden)
    if community.id <= 0 or (not community.access_hash and ((not minimal and not forbidden) or not community.title)):
        return None
    raw: dict[str, object] = {"title": community.title, "_miniproto_community": True}
    if minimal:
        raw["_miniproto_min"] = True
    else:
        raw["_miniproto_complete"] = True
    return PeerCacheEntry(id=community.id, kind="channel", access_hash=community.access_hash or None, raw=raw)


def _raw_usernames(raw: object) -> list[str]:
    """Collect the primary and alternate raw usernames without duplicates.

    Args:
        raw: Raw Telegram object that may expose username fields.
    """
    values: list[str] = []
    primary = getattr(raw, "username", None)
    if isinstance(primary, str) and primary:
        values.append(primary)
    for item in _iter_attr(raw, "usernames"):
        if not bool(getattr(item, "active", False)):
            continue
        username = getattr(item, "username", None)
        if isinstance(username, str) and username and username not in values:
            values.append(username)
    return values


def _merge_entries(
    existing: Iterable[PeerCacheEntry], incoming: Iterable[PeerCacheEntry]
) -> tuple[PeerCacheEntry, ...]:
    """Merge incoming peer entries using the session's canonical merge policy.

    Args:
        existing: Current canonical peer entries.
        incoming: Newly observed peer entries.
    """
    return merge_peer_entries(existing, incoming)


def _identity_updated_from_entries(
    current: UserIdentity | None, entries: Iterable[PeerCacheEntry]
) -> UserIdentity | None:
    """Refresh matching self-identity fields from newly received cache entries.

    Args:
        current: Existing authenticated identity, if any.
        entries: Newly observed cache entries that may update self fields.
    """
    if current is None:
        return None
    for entry in entries:
        if entry.id != current.id or entry.kind not in {"self", "user"}:
            continue
        raw = entry.raw or {}
        if raw.get("_miniproto_min"):
            current = replace(
                current,
                access_hash=entry.access_hash or current.access_hash,
                is_premium=bool(raw.get("is_premium", current.is_premium)),
            )
            continue
        complete = raw.get("_miniproto_complete") is True
        replace_names = complete or raw.get("_miniproto_replace_names")
        replace_phone = complete or raw.get("_miniproto_replace_phone")
        first_name = _optional_str(raw.get("first_name"))
        last_name = _optional_str(raw.get("last_name"))
        current = UserIdentity(
            id=current.id,
            access_hash=entry.access_hash or current.access_hash,
            is_bot=bool(raw.get("is_bot", current.is_bot)),
            is_premium=bool(raw.get("is_premium", current.is_premium)),
            username=entry.username if replace_names else entry.username or current.username,
            phone=entry.phone if replace_phone else entry.phone or current.phone,
            first_name=first_name if replace_names else first_name or current.first_name,
            last_name=last_name if replace_names else last_name or current.last_name,
        )
    return current


def _user_from_identity(identity: UserIdentity) -> User:
    """Project durable self-identity storage into the public self user model.

    Args:
        identity: Durable authenticated identity to expose.
    """
    return User(
        id=identity.id,
        access_hash=identity.access_hash,
        is_bot=identity.is_bot,
        is_premium=identity.is_premium,
        username=identity.username,
        phone=identity.phone,
        first_name=identity.first_name,
        last_name=identity.last_name,
        is_self=True,
    )


def _user_from_raw_user(user: types.User, *, force_self: bool = False) -> User:
    """Project a raw Telegram user into the public user model.

    Args:
        user: Raw Telegram user to project.
        force_self: Mark the public user as self regardless of raw state.
    """
    return User(
        id=user.id,
        access_hash=None if user.min and user.phone != "" else user.access_hash or None,
        is_bot=user.bot,
        is_premium=user.premium,
        username=user.username,
        phone=user.phone,
        first_name=user.first_name,
        last_name=user.last_name,
        is_self=force_self or user.self_,
        raw=user,
    )


def _identity_from_user(user: User) -> UserIdentity:
    """Project a public user into the durable identity storage model.

    Args:
        user: Public user to persist as an authenticated identity.
    """
    return UserIdentity(
        id=user.id,
        access_hash=user.access_hash,
        is_bot=user.is_bot,
        is_premium=user.is_premium,
        username=user.username,
        phone=user.phone,
        first_name=user.first_name,
        last_name=user.last_name,
    )


def _peer_from_entry(entry: PeerCacheEntry) -> Peer:
    """Project a cached entry into a public peer reference.

    Args:
        entry: Cached peer entry to project.
    """
    return Peer(id=entry.id, kind=entry.kind, access_hash=entry.access_hash or None)


def _resolve_numeric_peer_from_record(record: SessionRecord, value: int) -> Peer | None:
    """Resolve an external numeric peer ID from an unindexed session record.

    Args:
        record: Session record whose cached peers are searched.
        value: Telegram numeric ID using signed chat/channel conventions.
    """
    for preferred_kind, peer_id in _numeric_candidates(value):
        entry = _find_entry(record.peers, kind=preferred_kind, id=peer_id) if preferred_kind else None
        if entry is not None:
            return _peer_from_entry(entry)
        if preferred_kind is None:
            selected = _select_entry_by_id(record.peers, peer_id)
            if selected is not None:
                return _peer_from_entry(selected)
            if record.user is not None and record.user.id == peer_id:
                return _user_from_identity(record.user).peer
    return None


def _peer_from_raw_peer(raw_peer: object, entries: Iterable[PeerCacheEntry]) -> Peer | None:
    """Convert a raw peer ID using newly extracted entries for access hashes.

    Args:
        raw_peer: Raw Telegram peer identifier to convert.
        entries: Newly extracted entries supplying peer kind and access hash.
    """
    cached = tuple(entries)
    if isinstance(raw_peer, types.PeerUser):
        entry = _find_entry(cached, kind="self", id=raw_peer.user_id) or _find_entry(
            cached, kind="user", id=raw_peer.user_id
        )
        return Peer(
            id=raw_peer.user_id,
            kind=entry.kind if entry is not None else "user",
            access_hash=None if entry is None else entry.access_hash,
        )
    if isinstance(raw_peer, types.PeerChat):
        return Peer(id=raw_peer.chat_id, kind="chat")
    if isinstance(raw_peer, types.PeerChannel):
        entry = _find_entry(cached, kind="channel", id=raw_peer.channel_id)
        return Peer(id=raw_peer.channel_id, kind="channel", access_hash=None if entry is None else entry.access_hash)
    return None


def _find_entry(entries: Iterable[PeerCacheEntry], *, kind: PeerKind | None, id: int) -> PeerCacheEntry | None:
    """Find the first entry matching an ID and optional peer kind.

    Args:
        entries: Entries to scan in source order.
        kind: Required kind or ``None`` for any kind.
        id: Telegram peer ID to match.
    """
    for entry in entries:
        if entry.id == id and (kind is None or entry.kind == kind):
            return entry
    return None


def _select_entry_by_id(entries: Iterable[PeerCacheEntry], id: int) -> PeerCacheEntry | None:
    """Choose an ID owner with stable self/user/chat/channel precedence.

    Args:
        entries: Entries to consider.
        id: Telegram peer ID shared by candidate entries.
    """
    candidates = tuple(entry for entry in entries if entry.id == id)
    for kind in ("self", "user", "chat", "channel"):
        selected = next((entry for entry in candidates if entry.kind == kind), None)
        if selected is not None:
            return selected
    return None


def _find_username_entry(entries: Iterable[PeerCacheEntry], username: str) -> PeerCacheEntry | None:
    """Find a non-expired matching username entry by scanning a record.

    Args:
        entries: Cached peer entries to scan.
        username: User-entered username to normalize and locate.
    """
    normalized = _normalize_username(username)
    if normalized is None:
        return None
    now = datetime.now(UTC)
    for entry in entries:
        if _username_is_fresh(entry, normalized, now) and _entry_has_username(entry, normalized):
            return entry
    return None


def _username_is_fresh(entry: PeerCacheEntry, username: str, now: datetime) -> bool:
    """Check one alias's own observation time, rejecting unknown or future times.

    Args:
        entry: Cached owner whose alias time is inspected.
        username: Normalized username being resolved.
        now: Current UTC lookup time.
    """
    if entry.username_observed_at is None:
        return False
    observed_at = entry.username_observed_at.get(username)
    return observed_at is not None and observed_at <= now and now - observed_at <= USERNAME_CACHE_TTL


def _entry_has_username(entry: PeerCacheEntry, username: str) -> bool:
    """Return whether normalized primary or alternate usernames contain a value.

    Args:
        entry: Cached peer entry to inspect.
        username: Normalized username sought in primary or alternate values.
    """
    if _normalize_username(entry.username or "") == username:
        return True
    raw = entry.raw if isinstance(entry.raw, Mapping) else {}
    raw_usernames = raw.get("usernames", ())
    if not isinstance(raw_usernames, Iterable) or isinstance(raw_usernames, str | bytes):
        return False
    return any(_normalize_username(str(item)) == username for item in raw_usernames)


def _validate_peer_id(kind: PeerKind, peer_id: int) -> None:
    """Reject IDs outside the MTProto ranges, including the reserved secret chat interval.

    Args:
        kind: Expected user, chat or channel namespace.
        peer_id: Positive MTProto identifier after removing any signed dialog offset.
    """
    if (
        type(peer_id) is int
        and peer_id > 0
        and (
            (kind == "user" and peer_id <= _MAX_USER_ID)
            or (kind == "chat" and peer_id < _CHANNEL_OFFSET)
            or (kind == "channel" and (peer_id <= _MAX_CHANNEL_ID or _MIN_MONOFORUM_ID <= peer_id <= _MAX_MONOFORUM_ID))
        )
    ):
        return
    raise NotFound(f"{kind} id is outside Telegram's supported ranges")


def _numeric_candidates(value: int) -> tuple[tuple[PeerKind | None, int], ...]:
    """Decode Telegram's signed chat and channel ID conventions.

    Args:
        value: User-facing signed or unsigned numeric peer ID.
    """
    if value >= 0:
        return ((None, value),)
    raw = abs(value)
    if raw >= _CHANNEL_OFFSET:
        _validate_peer_id("channel", raw - _CHANNEL_OFFSET)
        return (("channel", raw - _CHANNEL_OFFSET),)
    return (("chat", raw),)


def _maybe_int(value: str) -> int | None:
    """Parse an integer reference without exposing conversion errors.

    Args:
        value: User-entered potential numeric peer ID.
    """
    try:
        return int(value)
    except ValueError:
        return None


def _normalize_phone(value: str | None) -> str | None:
    """Keep only phone digits, returning ``None`` for absent or digitless values.

    Args:
        value: Optional user-entered phone reference.
    """
    if not value:
        return None
    value = value.removeprefix("+")
    if value.isdigit():
        return value
    digits = "".join(character for character in value if character.isdigit())
    return digits or None


def _iter_attr(raw: object, attr: str) -> tuple[object, ...]:
    """Return tuple or list attributes as a safe immutable iterable.

    Args:
        raw: Object whose attribute is inspected.
        attr: Attribute name expected to contain a tuple or list.
    """
    value = getattr(raw, attr, ())
    if isinstance(value, tuple):
        return cast("tuple[object, ...]", value)
    if isinstance(value, list):
        return tuple(value)
    return ()


def _optional_str(value: object) -> str | None:
    """Convert a present optional value to string while preserving ``None``.

    Args:
        value: Optional value to render as string.
    """
    return None if value is None else str(value)


__all__ = ["PeerCache", "input_channel_from_peer", "input_peer_from_peer", "input_user_from_peer"]
