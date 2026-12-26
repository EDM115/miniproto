from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Literal

import pytest

import miniproto.peers as peers_module
from miniproto import (
    AuthKey,
    Client,
    ClientConfig,
    DCOption,
    EncryptedSQLiteSessionStorage,
    InMemorySessionStorage,
    Peer,
    SessionRecord,
    UserIdentity,
    event_loop,
)
from miniproto.errors import NotFound, RpcError, Unauthorized
from miniproto.peers import (
    PeerCache,
    _find_username_entry,
    _merge_entries,
    _raw_usernames,
    input_channel_from_peer,
    input_peer_from_peer,
    input_user_from_peer,
)
from miniproto.raw import functions, types
from miniproto.session.models import PeerCacheEntry, UpdateState, session_record_from_mapping, session_record_to_mapping
from miniproto.session.peer_merge import _full_observation_revision, merge_peer_entry
from miniproto.session.storage import SessionPayload, deserialize_session_data, serialize_session_data
from miniproto.updates.manager import UpdateManager
from miniproto.updates.state import EntityReference, UpdateCursor, entity_reference_from_peer

AUTH_KEY = b"p" * 256


class MutationOnlySessionStorage(InMemorySessionStorage):
    async def save(self, data: SessionPayload) -> None:
        del data
        raise AssertionError("peer persistence must use atomic mutate")


class CountingSessionStorage(InMemorySessionStorage):
    def __init__(self, initial: SessionRecord) -> None:
        super().__init__(initial)
        self.load_count = 0

    async def load(self):
        self.load_count += 1
        return await super().load()


class PostCommitCancellationStorage(InMemorySessionStorage):
    def __init__(self, initial: SessionRecord) -> None:
        super().__init__(initial)
        self.committed = asyncio.Event()

    async def mutate(self, transform):
        committed = await super().mutate(transform)
        self.committed.set()
        await asyncio.Event().wait()
        return committed


class InterleavingPeerStorage(InMemorySessionStorage):
    def __init__(self, initial: SessionRecord) -> None:
        super().__init__(initial)
        self.external_entry: PeerCacheEntry | None = None

    async def mutate(self, transform):
        external = self.external_entry
        self.external_entry = None
        if external is not None:

            def add_external(payload):
                record = session_record_from_mapping(payload or {})
                return SessionRecord(
                    dc_id=record.dc_id,
                    auth_key=record.auth_key,
                    dc_options=record.dc_options,
                    user=record.user,
                    update_state=record.update_state,
                    peers=(*record.peers, external),
                    metadata=record.metadata,
                )

            await super().mutate(add_external)
        return await super().mutate(transform)


class PausingLoadStorage(InMemorySessionStorage):
    def __init__(self, initial: SessionRecord) -> None:
        super().__init__(initial)
        self.load_started = asyncio.Event()
        self.release_load = asyncio.Event()
        self.pause_next_load = True

    async def load(self):
        if self.pause_next_load:
            self.pause_next_load = False
            self.load_started.set()
            await self.release_load.wait()
        return await super().load()


class FailingMutationStorage(InMemorySessionStorage):
    def __init__(self, initial: SessionRecord) -> None:
        super().__init__(initial)
        self.fail_mutation = False

    async def mutate(self, transform):
        if self.fail_mutation:
            raise RuntimeError("injected pre-commit failure")
        return await super().mutate(transform)


@dataclass(slots=True)
class FakeSender:
    responses: list[object]
    requests: list[object] = field(default_factory=list)
    is_connected: bool = True

    async def request(
        self,
        body: bytes | object,
        *,
        content_related: bool = True,
        retry_safe: bool,
        request_timeout: float | None = None,
    ) -> object:
        del content_related, retry_safe, request_timeout
        self.requests.append(body)
        if not self.responses:
            raise AssertionError("fake sender has no queued response")
        return self.responses.pop(0)

    async def disconnect(self) -> None:
        self.is_connected = False


def run(coro):
    return event_loop.run(coro)


def storage_with_record() -> InMemorySessionStorage:
    return InMemorySessionStorage(
        SessionRecord(
            dc_id=2,
            auth_key=AuthKey(dc_id=2, key=AUTH_KEY, key_id=123),
            dc_options=(DCOption(id=2, ip_address="127.0.0.1", port=443),),
        )
    )


def inner_request(wrapped: object) -> object:
    if isinstance(wrapped, functions.InvokeWithoutUpdates):
        wrapped = wrapped.query
    if isinstance(wrapped, functions.InvokeWithLayer):
        assert isinstance(wrapped.query, functions.InitConnection)
        return wrapped.query.query
    return wrapped


def test_get_me_fetches_generated_users_get_users_and_persists_self_identity() -> None:
    async def scenario() -> None:
        storage = storage_with_record()
        sender = FakeSender([(types.User(self_=True, id=42, access_hash=9900, username="alice", first_name="Alice"),)])
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender = sender
        await client.connect()
        me = await client.get_me()
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.UsersGetUsers)
        assert isinstance(request.id[0], types.InputUserSelf)
        assert me.id == 42
        assert me.peer == Peer(id=42, kind="self", access_hash=9900)
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.user == UserIdentity(id=42, access_hash=9900, username="alice", first_name="Alice")
        assert record.peers[0].kind == "self"
        assert record.peers[0].username == "alice"

    run(scenario())


def test_peer_cache_persists_with_atomic_mutation_and_preserves_unrelated_domains() -> None:
    async def scenario() -> None:
        storage = MutationOnlySessionStorage(
            SessionRecord(dc_id=2, update_state=UpdateState(pts=17), metadata={"server_salt": 123})
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        await client._peer_cache.remember_raw_entities(types.User(id=42, access_hash=9000, username="alice"))
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.update_state.pts == 17
        assert record.metadata["server_salt"] == 123
        assert record.peers[0].id == 42

    run(scenario())


def test_get_me_uses_cached_identity_without_raw_request() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                auth_key=AuthKey(dc_id=2, key=AUTH_KEY),
                update_state=UpdateState(pts=1),
                user=UserIdentity(id=42, access_hash=9900, username="alice"),
            )
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        me = await client.get_me()
        assert me.username == "alice"
        assert me.peer == Peer(id=42, kind="self", access_hash=9900)

    run(scenario())


def test_get_me_premium_refresh_and_passive_membership_change() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage()
        cache = PeerCache(
            ClientConfig(api_id=1, api_hash="offline"),
            storage,
            lambda _: (types.User(id=42, self_=True, premium=True),),
        )
        assert (await cache.get_me()).is_premium
        assert (await cache.get_me()).is_premium
        record = session_record_from_mapping(await storage.load() or {})
        assert record.user is not None and record.user.is_premium
        await cache.remember_raw_entities(types.User(id=42, self_=True, premium=False))
        assert not (await cache.get_me()).is_premium

    run(scenario())


def test_authorized_get_me_checks_revisions_without_reloading_warm_identity() -> None:
    async def scenario() -> None:
        user = UserIdentity(id=51, username="member")
        storage = CountingSessionStorage(SessionRecord(user=user, auth_key=AuthKey(dc_id=2, key=AUTH_KEY)))
        cache = PeerCache(
            ClientConfig(api_id=1, api_hash="offline"), storage, lambda request: pytest.fail(str(request))
        )
        for _ in range(3):
            assert (await cache.get_me(require_auth_key=True)).id == user.id
        assert storage.load_count == 1
        await storage.save(SessionRecord(user=user))
        for refresh in (False, True):
            with pytest.raises(Unauthorized, match="authorized session"):
                await cache.get_me(refresh=refresh, require_auth_key=True)
        assert storage.load_count == 2

    run(scenario())


@pytest.mark.parametrize("change", ["account", "key", "same-key-login"])
def test_in_flight_username_lookup_cannot_commit_across_logins(change: str) -> None:
    async def scenario() -> None:
        original = SessionRecord(user=UserIdentity(id=51), auth_key=AuthKey(dc_id=2, key=AUTH_KEY))
        replacement = SessionRecord(
            user=UserIdentity(id=52 if change == "account" else 51),
            auth_key=AuthKey(dc_id=2, key=b"q" * 256 if change == "key" else AUTH_KEY),
            peers=(PeerCacheEntry(id=7, kind="user", access_hash=88),),
        )
        storage = InMemorySessionStorage(original)
        requests: list[object] = []

        async def remote(request: object) -> object:
            requests.append(request)
            assert cache.is_resolving_peer(request)
            await storage.save(replacement)
            if change == "same-key-login":
                cache._invalidate_login()
            return types.ContactsResolvedPeer(
                peer=types.PeerUser(user_id=7), users=(types.User(id=7, access_hash=77, username="previous"),), chats=()
            )

        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), storage, remote)
        with pytest.raises(Unauthorized, match="login changed"):
            await cache.resolve_peer("@previous")
        assert not cache.is_resolving_peer(requests[0])
        assert session_record_from_mapping(await storage.load() or {}) == replacement
        assert await cache.resolve_input_peer(7) == types.InputPeerUser(user_id=7, access_hash=88)

    run(scenario())


def test_login_change_during_queued_observation_cannot_insert_old_peer() -> None:
    async def scenario() -> None:
        storage = PausingLoadStorage(SessionRecord(user=UserIdentity(id=51), auth_key=AuthKey(dc_id=2, key=AUTH_KEY)))
        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), storage, lambda _: ())
        old = asyncio.create_task(cache.remember_raw_entities(types.User(id=7, access_hash=77)))
        await storage.load_started.wait()
        cache._invalidate_login()
        storage.release_load.set()
        with pytest.raises(Unauthorized, match="login changed"):
            await old
        assert not session_record_from_mapping(await storage.load() or {}).peers

    run(scenario())


@pytest.mark.parametrize("already_classified", [False, True])
def test_peer_rpc_error_preserves_the_original_cause(already_classified: bool) -> None:
    async def scenario() -> None:
        original = NotFound("missing peer") if already_classified else RpcError("missing peer", code=404)
        request: object | None = None

        def invoke(raw: object) -> object:
            nonlocal request
            request = raw
            raise original

        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), InMemorySessionStorage(), invoke)
        with pytest.raises(NotFound) as failure:
            await cache.resolve_peer("@unknown")
        assert failure.value.__cause__ is (None if already_classified else original)
        assert (failure.value is original) is already_classified
        assert request is not None and not cache.is_resolving_peer(request)

    run(scenario())


@pytest.mark.parametrize("community_id", [1_090_000_000_001, 1_500_000_000_009])
def test_community_chat_vectors_preserve_channel_access_and_withdraw_forbidden_hashes(community_id: int) -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage()
        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)
        cache = PeerCache(config, storage, lambda _: types.MessagesDialogs(dialogs=(), messages=(), users=(), chats=()))
        peer = Peer(id=community_id, kind="channel")

        async def observe(*chats: object) -> None:
            result = types.MessagesChats(chats=chats)
            await cache.remember_raw_entities(types.MessagesChats.deserialize(result.serialize()))

        minimal = types.Community(
            id=community_id, title="Team", photo=types.ChatPhotoEmpty(), date=1, min=True, access_hash=61
        )
        await observe(minimal)
        assert input_channel_from_peer(await cache.resolve_peer(peer)) == types.InputChannel(
            channel_id=community_id, access_hash=61
        )
        await observe(
            types.Community(id=community_id, title="Team", photo=types.ChatPhotoEmpty(), date=2, access_hash=73),
            minimal,
        )
        restored = PeerCache(config, storage, lambda _: ())
        assert input_channel_from_peer(await restored.resolve_peer(peer)) == types.InputChannel(
            channel_id=community_id, access_hash=73
        )
        await observe(types.CommunityForbidden(id=community_id, title="Team", access_hash=84))
        assert (await cache.resolve_peer(peer)).access_hash == 84
        await observe(types.CommunityForbidden(id=community_id, title="Team"))
        with pytest.raises(NotFound):
            await cache.resolve_peer(peer)

    run(scenario())


def test_nested_peer_observations_keep_the_first_valid_source_and_every_full_change() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage()
        client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
        cache = client._peer_cache
        minimal = types.User(id=19, min=True, access_hash=299)
        source = types.Channel(id=99, access_hash=199, title="Source", photo=types.ChatPhotoEmpty(), date=101)
        updates = tuple(
            types.UpdateNewMessage(
                pts=i + 1,
                pts_count=1,
                message=types.Message(
                    id=message_id,
                    peer_id=types.PeerChannel(channel_id=99),
                    from_id=types.PeerUser(user_id=sender),
                    message="hello",
                    date=101,
                ),
            )
            for i, (message_id, sender) in enumerate(((0, 19), (1, 23), (2, 19), (3, 19)))
        )
        envelope = types.Updates(users=(minimal,), chats=(source,), updates=updates, date=101, seq=2)
        await cache.remember_raw_entities(
            (
                types.HelpSupport(phone_number="", user=types.User(id=7, access_hash=17, username="old")),
                types.ChatInviteAlready(chat=types.ChatForbidden(id=7, title="Group")),
                types.MessagesInvitedUsers(updates=envelope, missing_invitees=()),
                types.UserEmpty(id=0),
                types.User(id=7, access_hash=27, username="new"),
            )
        )
        assert await cache.resolve_peer("@new") == Peer(id=7, kind="user", access_hash=27)
        assert await cache.resolve_peer(-7) == Peer(id=7, kind="chat")
        assert await cache.resolve_input_peer(19) == types.InputPeerUserFromMessage(
            peer=types.InputPeerChannel(channel_id=99, access_hash=199), msg_id=2, user_id=19
        )
        await cache.remember_raw_entities(
            types.Channel(id=99, access_hash=299, title="Updated", photo=types.ChatPhotoEmpty(), date=102)
        )
        assert await cache.resolve_input_peer(19) == types.InputPeerUserFromMessage(
            peer=types.InputPeerChannel(channel_id=99, access_hash=299), msg_id=2, user_id=19
        )
        record = session_record_from_mapping(await storage.load() or {})
        assert [(peer.kind, peer.id) for peer in record.peers] == [
            ("user", 7),
            ("chat", 7),
            ("user", 19),
            ("channel", 99),
        ]
        assert _find_username_entry(record.peers, "old") is None
        assert record.peers[0].raw and record.peers[0].raw["_miniproto_full_observation_revision"] == 2

    run(scenario())


@pytest.mark.parametrize("sqlite", [False, True], ids=["memory", "sqlite"])
def test_client_peer_batch_preserves_unrelated_entries_and_canonical_owner_order(tmp_path: Path, sqlite: bool) -> None:
    async def scenario() -> None:
        record = SessionRecord(
            dc_id=2,
            user=UserIdentity(id=51, username="old"),
            auth_key=AuthKey(dc_id=2, key=AUTH_KEY),
            metadata={"state": [17, {"key": "value"}]},
            peers=(
                PeerCacheEntry(id=51, kind="user", username="old", access_hash=151),
                PeerCacheEntry(id=1, kind="chat", raw={"title": "Original"}),
                PeerCacheEntry(id=2, kind="user", username="second", access_hash=202),
                PeerCacheEntry(id=3, kind="user", username="shared", phone="12345", access_hash=303),
                PeerCacheEntry(id=51, kind="channel", username="other", access_hash=451),
            ),
        )
        backend = (
            EncryptedSQLiteSessionStorage(tmp_path / "peers.sqlite", key=b"offline-peer-storage-key")
            if sqlite
            else InMemorySessionStorage()
        )
        try:
            await backend.save(record)
            client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=backend))
            cache = client._peer_cache
            assert await cache.resolve_peer(51) == Peer(id=51, kind="self")
            before = cache.index_stats
            await cache.remember_raw_entities(
                (
                    types.User(id=51, self_=True, username="shared", phone="12345", access_hash=511),
                    types.User(id=4, username="shared", phone="12345", access_hash=404),
                    types.User(id=2, username="shared", phone="12345", access_hash=222),
                    types.User(id=51, username="shared", phone="12345", access_hash=512),
                )
            )
            assert cache.index_stats["rebuilds"] == before["rebuilds"]
            assert await cache.resolve_peer(51) == Peer(id=51, kind="self", access_hash=512)
            assert await cache.resolve_peer("@other") == Peer(id=51, kind="channel", access_hash=451)
            for alias in ("@shared", "+12345"):
                assert await cache.resolve_peer(alias) == Peer(id=2, kind="user", access_hash=222)
            await cache.remember_raw_entities(types.User(id=2, username="updated", access_hash=223))
            durable = session_record_from_mapping(await backend.load() or {})
            assert durable.auth_key == record.auth_key and durable.metadata == record.metadata
            assert durable.update_state == record.update_state and durable.user == UserIdentity(
                id=51, access_hash=512, username="shared", phone="12345"
            )
            assert [(peer.kind, peer.id) for peer in durable.peers] == [
                ("chat", 1),
                ("user", 2),
                ("user", 3),
                ("channel", 51),
                ("self", 51),
                ("user", 4),
            ]
            for index in (0, 2, 3):
                assert durable.peers[index] == record.peers[index + 1]
            reloaded = PeerCache(client.config, backend, lambda _: pytest.fail("unexpected RPC"))
            for alias in ("@shared", "+12345"):
                assert (
                    await cache.resolve_peer(alias)
                    == await reloaded.resolve_peer(alias)
                    == Peer(id=3, kind="user", access_hash=303)
                )
        finally:
            await backend.close()

    run(scenario())


def test_resolve_peer_fills_missing_access_hash_from_cache() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(peers=(PeerCacheEntry(id=7, kind="user", access_hash=77, username="alice"),))
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        resolved = await client.resolve_peer(Peer(id=7, kind="user"))
        assert resolved == Peer(id=7, kind="user", access_hash=77)

    run(scenario())


def test_resolve_username_uses_case_insensitive_cache() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                peers=(
                    PeerCacheEntry(
                        id=7, kind="user", access_hash=77, username="Alice", raw={"usernames": ["AliceAlt"]}
                    ),
                )
            )
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        assert await client.resolve_peer("@alicealt") == Peer(id=7, kind="user", access_hash=77)

    run(scenario())


def test_resolve_username_refreshes_stale_cached_usernames() -> None:
    async def scenario() -> None:
        old = datetime.now(UTC) - timedelta(days=2)
        storage = InMemorySessionStorage(
            SessionRecord(peers=(PeerCacheEntry(id=7, kind="user", access_hash=77, username="Alice", updated_at=old),))
        )
        sender = FakeSender(
            [
                types.ContactsResolvedPeer(
                    peer=types.PeerUser(user_id=8),
                    users=(types.User(id=8, access_hash=88, username="Alice"),),
                    chats=(),
                )
            ]
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender = sender
        await client.connect()
        assert await client.resolve_peer("@alice") == Peer(id=8, kind="user", access_hash=88)
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.ContactsResolveUsername)

    run(scenario())


def test_resolve_username_fetches_contacts_resolve_username_and_caches_access_hash() -> None:
    async def scenario() -> None:
        storage = storage_with_record()
        sender = FakeSender(
            [
                types.ContactsResolvedPeer(
                    peer=types.PeerUser(user_id=8), users=(types.User(id=8, access_hash=88, username="Bob"),), chats=()
                )
            ]
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender = sender
        await client.connect()
        resolved = await client.resolve_peer("https://t.me/Bob")
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.ContactsResolveUsername)
        assert request.username == "bob"
        assert resolved == Peer(id=8, kind="user", access_hash=88)
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.peers[0].username == "Bob"
        assert record.peers[0].access_hash == 88

    run(scenario())


def test_min_user_and_channel_entities_do_not_poison_cached_access_hashes() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage()
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        await client._peer_cache.remember_raw_entities(
            types.ContactsResolvedPeer(
                peer=types.PeerUser(user_id=7),
                users=(types.User(id=7, access_hash=77, min=True, username="alice"),),
                chats=(
                    types.Channel(
                        id=123,
                        access_hash=999,
                        min=True,
                        title="Channel",
                        photo=types.ChatPhotoEmpty(),
                        date=1_700_000_000,
                        username="channel",
                    ),
                ),
            )
        )
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert any(peer.id == 7 and peer.access_hash is None for peer in record.peers)
        assert any(peer.id == 123 and peer.access_hash is None for peer in record.peers)
        await client._peer_cache.remember_raw_entities(
            types.ContactsResolvedPeer(
                peer=types.PeerUser(user_id=7),
                users=(types.User(id=7, access_hash=78, username="alice"),),
                chats=(
                    types.Channel(
                        id=123,
                        access_hash=1000,
                        title="Channel",
                        photo=types.ChatPhotoEmpty(),
                        date=1_700_000_001,
                        username="channel",
                    ),
                ),
            )
        )
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert any(peer.id == 7 and peer.access_hash == 78 for peer in record.peers)
        assert any(peer.id == 123 and peer.access_hash == 1000 for peer in record.peers)

    run(scenario())


@pytest.mark.parametrize("route", ["history", "push", "difference"])
def test_min_peers_use_message_sources_until_full_hash_is_available(route: str) -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage()
        config = ClientConfig(api_id=1, api_hash="offline")

        async def no_rpc(request: object) -> object:
            raise AssertionError(f"unexpected peer request {type(request).__name__}")

        cache = PeerCache(config, storage, no_rpc)
        sender = types.User(id=7, min=True, access_hash=777, username="Sender", phone="+15550987")
        mentioned = types.User(id=8, min=True)
        unrelated = types.User(id=9, min=True, access_hash=999)
        users = (sender, mentioned, unrelated, types.UserEmpty(id=0))
        source = types.Channel(id=123, access_hash=8822, title="Source", photo=types.ChatPhotoEmpty(), date=101)
        forwarded = types.Channel(
            id=7, min=True, access_hash=778, title="Forwarded", photo=types.ChatPhotoEmpty(), date=101
        )
        chats = (source, forwarded)
        message = types.Message(
            id=34,
            peer_id=types.PeerChannel(channel_id=123),
            from_id=types.PeerUser(user_id=7),
            fwd_from=types.MessageFwdHeader(date=100, from_id=types.PeerChannel(channel_id=7), channel_post=95),
            message="Alice",
            entities=(types.MessageEntityMentionName(offset=0, length=5, user_id=8),),
            date=101,
        )
        if route == "history":
            await cache.remember_raw_entities(
                types.MessagesMessages(messages=(message,), topics=(), users=users, chats=chats)
            )
        elif route == "push":
            await UpdateManager(config, storage, no_rpc).handle_raw_update(
                types.Updates(
                    updates=(types.UpdateNewChannelMessage(message=message, pts=1, pts_count=1),),
                    users=users,
                    chats=chats,
                    date=101,
                    seq=0,
                )
            )
        else:
            await cache.remember_raw_entities(
                types.UpdatesChannelDifference(
                    pts=1, new_messages=(message,), other_updates=(), users=users, chats=chats
                )
            )
        record = session_record_from_mapping(await storage.load() or {})
        assert len(record.peers) == 5
        unrelated_entry = next(peer for peer in record.peers if peer.id == 9)
        assert unrelated_entry.access_hash is None
        assert "_miniproto_from_message" not in (unrelated_entry.raw or {})
        sender_entry = next(peer for peer in record.peers if peer.id == 7 and peer.kind == "user")
        assert sender_entry.access_hash is None
        assert (sender_entry.raw or {})["_miniproto_min_access_hash"] == 777
        restored = InMemorySessionStorage(deserialize_session_data(serialize_session_data(record)))
        cache = PeerCache(config, restored, no_rpc)
        location = types.InputPeerChannel(channel_id=123, access_hash=8822)
        sender_input = types.InputPeerUserFromMessage(peer=location, msg_id=34, user_id=7)
        for reference in (7, "@sender", "+15550987", Peer(id=7, kind="user")):
            assert await cache.resolve_input_peer(reference) == sender_input
        assert input_user_from_peer(await cache.resolve_peer(8)) == types.InputUserFromMessage(
            peer=location, msg_id=34, user_id=8
        )
        assert await cache.resolve_input_peer(-1_000_000_000_007) == types.InputPeerChannelFromMessage(
            peer=location, msg_id=34, channel_id=7
        )
        assert input_channel_from_peer(
            await cache.resolve_peer(Peer(id=7, kind="channel"))
        ) == types.InputChannelFromMessage(peer=location, msg_id=34, channel_id=7)
        await cache.remember_raw_entities(
            types.Channel(id=123, access_hash=8823, title="Source", photo=types.ChatPhotoEmpty(), date=102)
        )
        assert await cache.resolve_input_peer(7) == types.InputPeerUserFromMessage(
            peer=types.InputPeerChannel(channel_id=123, access_hash=8823), msg_id=34, user_id=7
        )
        await cache.remember_raw_entities(types.User(id=7, access_hash=55, username="Full"))
        await cache.remember_raw_entities(sender)
        assert await cache.resolve_input_peer(7) == types.InputPeerUser(user_id=7, access_hash=55)
        upgraded = next(
            peer
            for peer in session_record_from_mapping(await restored.load() or {}).peers
            if peer.id == 7 and peer.kind == "user"
        )
        assert upgraded.username == "Full" and upgraded.phone is None
        assert "_miniproto_from_message" not in (upgraded.raw or {})
        assert "_miniproto_min_access_hash" not in (upgraded.raw or {})

    run(scenario())


@pytest.mark.parametrize("bot", [True, False])
def test_from_message_basic_group_context_and_bot_zero_hash(bot: bool) -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(user=UserIdentity(id=51, is_bot=bot)))
        cache = PeerCache(
            ClientConfig(api_id=1, api_hash="offline"), storage, lambda request: pytest.fail(str(request))
        )
        message = types.Message(
            id=34, peer_id=types.PeerChat(chat_id=10), from_id=types.PeerUser(user_id=52), message="Hello", date=100
        )
        await cache.remember_raw_entities(
            types.MessagesMessages(
                messages=(message,),
                users=(types.User(id=52, min=True, access_hash=987, username="user52"),),
                chats=(),
                topics=(),
            )
        )
        expected = (
            types.InputPeerUser(user_id=52, access_hash=0)
            if bot
            else types.InputPeerUserFromMessage(peer=types.InputPeerChat(chat_id=10), msg_id=34, user_id=52)
        )
        assert await cache.resolve_input_peer(52) == expected
        assert await cache.resolve_input_peer("@user52") == expected
        assert await cache.resolve_input_peer(Peer(id=52, kind="user")) == expected
        assert session_record_from_mapping(await storage.load() or {}).peers[0].access_hash is None

    run(scenario())


def test_min_user_empty_phone_allows_full_hash_without_overwriting_full_profile() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage()
        cache = PeerCache(
            ClientConfig(api_id=1, api_hash="offline"), storage, lambda request: pytest.fail(str(request))
        )
        await cache.remember_raw_entities(
            types.User(id=7, access_hash=77, first_name="Alice", last_name="Doe", username="primary", phone="15550001")
        )
        first = session_record_from_mapping(await storage.load() or {}).peers[0]
        await cache.remember_raw_entities(
            types.User(
                id=7, min=True, access_hash=78, first_name="Bob", last_name="Smith", username="secondary", phone=""
            )
        )
        updated = session_record_from_mapping(await storage.load() or {}).peers[0]
        assert (updated.username, updated.phone, updated.access_hash) == ("primary", "15550001", 78)
        assert updated.username_observed_at == first.username_observed_at
        assert updated.raw is not None and (updated.raw["first_name"], updated.raw["last_name"]) == ("Alice", "Doe")
        assert await cache.resolve_input_peer(7) == types.InputPeerUser(user_id=7, access_hash=78)
        await cache.remember_raw_entities(types.User(id=8, min=True, access_hash=79, phone="", username="old"))
        assert await cache.resolve_input_peer(8) == types.InputPeerUser(user_id=8, access_hash=79)
        await cache.remember_raw_entities(types.User(id=8, min=True, access_hash=80, phone="15550002"))
        updated = session_record_from_mapping(await storage.load() or {}).peers[1]
        assert (updated.username, updated.phone, updated.access_hash) == (None, "15550002", 79)
        assert updated.username_observed_at == {}

    run(scenario())


@pytest.mark.parametrize("bot", [True, False])
def test_photo_only_hash_is_used_only_for_profile_photo_locations(bot: bool) -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(user=UserIdentity(id=51, is_bot=bot)))
        requests: list[object] = []

        def remote(request: object) -> object:
            requests.append(request)
            return types.MessagesDialogs(dialogs=(), messages=(), users=(), chats=())

        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), storage, remote)
        await cache.remember_raw_entities(
            (
                types.User(id=7, min=True, access_hash=77, username="Alice", phone="15550001"),
                types.Channel(id=8, min=True, access_hash=-88, title="Channel", photo=types.ChatPhotoEmpty(), date=101),
            )
        )
        for reference in (7, "7", "@alice", "+15550001", Peer(id=7, kind="user")):
            assert await cache.resolve_peer_photo_location(
                reference, 123, big=True
            ) == types.InputPeerPhotoFileLocation(
                peer=types.InputPeerUser(user_id=7, access_hash=77), photo_id=123, big=True
            )
        assert await cache.resolve_peer_photo_location(-1_000_000_000_008, 234) == types.InputPeerPhotoFileLocation(
            peer=types.InputPeerChannel(channel_id=8, access_hash=-88), photo_id=234
        )
        assert not requests
        if bot:
            assert await cache.resolve_input_peer(7) == types.InputPeerUser(user_id=7, access_hash=0)
            assert not requests
        else:
            with pytest.raises(NotFound, match="access hash"):
                await cache.resolve_input_peer(7)
            assert len(requests) == 1 and isinstance(requests[0], functions.MessagesGetDialogs)
        await cache.remember_raw_entities(types.User(id=7, access_hash=78))
        assert await cache.resolve_peer_photo_location(7, 123) == types.InputPeerPhotoFileLocation(
            peer=types.InputPeerUser(user_id=7, access_hash=78), photo_id=123
        )
        assert await cache.resolve_input_peer(7) == types.InputPeerUser(user_id=7, access_hash=78)

    run(scenario())


def test_min_channel_replaces_public_handles_but_preserves_full_hash() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage()
        cache = PeerCache(
            ClientConfig(api_id=1, api_hash="offline"), storage, lambda request: pytest.fail(str(request))
        )
        await cache.remember_raw_entities(
            types.Channel(id=7, access_hash=77, username="old", title="Old", photo=types.ChatPhotoEmpty(), date=101)
        )
        await cache.remember_raw_entities(
            types.Channel(
                id=7,
                min=True,
                access_hash=78,
                title="New",
                usernames=(types.Username(username="new", active=True),),
                photo=types.ChatPhotoEmpty(),
                date=102,
            )
        )
        assert await cache.resolve_input_peer("@new") == types.InputPeerChannel(channel_id=7, access_hash=77)
        updated = session_record_from_mapping(await storage.load() or {}).peers[0]
        assert updated.raw is not None and updated.raw["title"] == "New"
        assert set(updated.username_observed_at or {}) == {"new"}
        assert _find_username_entry((updated,), "old") is None

    run(scenario())


def test_full_self_user_can_remove_cached_profile_fields_and_digitless_phone_never_matches() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                user=UserIdentity(id=51, access_hash=52, username="old", first_name="A", last_name="B", phone="1234")
            )
        )
        cache = PeerCache(
            ClientConfig(api_id=1, api_hash="offline"), storage, lambda request: pytest.fail(str(request))
        )
        await cache.remember_raw_entities(types.User(id=51, self_=True, first_name="Updated"))
        user = await cache.get_me()
        assert (user.username, user.first_name, user.last_name, user.phone, user.access_hash) == (
            None,
            "Updated",
            None,
            None,
            52,
        )
        for reference in ("+", "+invalid", "+1234"):
            with pytest.raises(NotFound):
                await cache.resolve_peer(reference)

    run(scenario())


def test_min_username_resolves_remotely_and_invite_urls_stay_out_of_username_lookup() -> None:
    async def scenario() -> None:
        requests: list[str] = []

        async def remote(request: object) -> object:
            assert isinstance(request, functions.ContactsResolveUsername)
            requests.append(request.username)
            return types.ContactsResolvedPeer(
                peer=types.PeerUser(user_id=71), users=(types.User(id=71, username="alice", access_hash=88),), chats=()
            )

        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), InMemorySessionStorage(), remote)
        await cache.remember_raw_entities(types.User(id=71, username="alice", min=True))
        for reference in (
            "https://t.me/alice?start=hello",
            "t.me/s/Alice/33",
            "http://telegram.me/Alice",
            "telegram.dog/ALICE#fragment",
            "https://Alice.t.me/34",
            "tg://resolve?domain=Alice&post=34",
            "tg:resolve?domain=alice#ignored",
        ):
            assert await cache.resolve_input_peer(reference) == types.InputPeerUser(user_id=71, access_hash=88)
        for invite in (
            "t.me/joinchat/abcdef",
            "https://t.me/+abc123",
            "t.me/c/100/34",
            "tg://join?invite=abcdef",
            "https://joinchat.t.me/abcdef",
            "https://t.me/share/url?url=x",
            "https://www.t.me/alice",
            "https://a.t.me",
            "https://unknown.example/alice",
            "tg://resolve?domain=alice&domain=bob",
            "tg://resolve?domain=alice&phone=123",
        ):
            with pytest.raises(NotFound):
                await cache.resolve_peer(invite)
        assert requests == ["alice"]

    run(scenario())


def test_direct_links_resolve_only_the_linked_monoforum() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage()
        monoforum_id = 1_002_147_483_649
        requests: list[object] = []

        def remote(request: object) -> object:
            requests.append(request)
            return types.ContactsResolvedPeer(
                peer=types.PeerChannel(channel_id=7),
                users=(),
                chats=(
                    types.Channel(
                        id=7,
                        title="Public",
                        broadcast=True,
                        broadcast_messages_allowed=True,
                        linked_monoforum_id=monoforum_id,
                        access_hash=71,
                        username="example",
                        photo=types.ChatPhotoEmpty(),
                        date=100,
                    ),
                    types.Channel(
                        id=monoforum_id,
                        title="Direct",
                        monoforum=True,
                        linked_monoforum_id=7,
                        access_hash=72,
                        photo=types.ChatPhotoEmpty(),
                        date=100,
                    ),
                ),
            )

        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), storage, remote)
        for reference in ("https://t.me/Example?direct", "tg://resolve?direct&domain=example", "example.t.me?direct"):
            assert await cache.resolve_input_peer(reference) == types.InputPeerChannel(
                channel_id=monoforum_id, access_hash=72
            )
        assert await cache.resolve_input_peer("t.me/example") == types.InputPeerChannel(channel_id=7, access_hash=71)
        await cache.remember_raw_entities(
            types.Channel(id=7, min=True, username="example", title="Changed", photo=types.ChatPhotoEmpty(), date=101)
        )
        with pytest.raises(NotFound, match="direct-message"):
            await cache.resolve_peer("t.me/example?direct")
        assert requests == [functions.ContactsResolveUsername(username="example")]

    run(scenario())


def test_forbidden_channel_preserves_aliases_and_stale_observations_preserve_hash() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(peers=(PeerCacheEntry(id=19, kind="channel", access_hash=21, username="retained"),))
        )
        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), storage, lambda _: ())
        await cache.remember_raw_entities(types.ChannelForbidden(id=19, access_hash=22, title="closed"))
        assert await cache.resolve_peer("@retained") == Peer(id=19, kind="channel", access_hash=22)
        latest = session_record_from_mapping(await storage.load() or {}).peers[0]
        earlier = PeerCacheEntry(
            id=19, kind="channel", access_hash=3, username="previous", updated_at=latest.updated_at - timedelta(days=1)
        )
        assert merge_peer_entry(latest, earlier) == latest

    run(scenario())


def test_legacy_duplicate_self_and_user_rows_resolve_to_one_account() -> None:
    async def scenario() -> None:
        old = PeerCacheEntry(id=72, kind="self", access_hash=8, username="alice")
        newer = PeerCacheEntry(id=72, kind="user", phone="+15551001", updated_at=old.updated_at + timedelta(seconds=1))
        storage = InMemorySessionStorage(SessionRecord(peers=(old, newer)))
        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), storage, lambda _: ())
        expected = Peer(id=72, kind="self", access_hash=8)
        assert await cache.resolve_peer(Peer(id=72, kind="user")) == expected
        assert await cache.resolve_peer("+15551001") == expected
        await cache.remember_raw_entities(types.User(id=45, access_hash=99))
        saved = session_record_from_mapping(await storage.load() or {})
        assert [(peer.id, peer.kind) for peer in saved.peers] == [(72, "self"), (45, "user")]

    run(scenario())


def test_bot_resolves_known_kinds_without_dialogs_or_persisting_zero_hashes() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                dc_id=2,
                user=UserIdentity(id=20, is_bot=True),
                peers=(PeerCacheEntry(kind="user", id=21), PeerCacheEntry(kind="channel", id=22, access_hash=77)),
            )
        )

        async def no_rpc(request: object) -> object:
            raise AssertionError(f"unexpected bot request {type(request).__name__}")

        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, no_rpc)
        assert await cache.resolve_input_peer(21) == types.InputPeerUser(user_id=21, access_hash=0)
        assert await cache.resolve_input_peer(Peer(id=23, kind="user")) == types.InputPeerUser(
            user_id=23, access_hash=0
        )
        assert await cache.resolve_input_peer(-42) == types.InputPeerChat(chat_id=42)
        assert await cache.resolve_input_peer(-1_000_000_000_024) == types.InputPeerChannel(
            channel_id=24, access_hash=0
        )
        assert await cache.resolve_input_peer(Peer(id=22, kind="channel")) == types.InputPeerChannel(
            channel_id=22, access_hash=77
        )
        with pytest.raises(NotFound, match="explicit Peer kind"):
            await cache.resolve_input_peer(1234)
        record = session_record_from_mapping(await storage.load() or {})
        assert [peer.access_hash for peer in record.peers] == [None, 77]
        await cache.remember_raw_entities(types.User(id=21, access_hash=123))
        assert await cache.resolve_input_peer(21) == types.InputPeerUser(user_id=21, access_hash=123)

    run(scenario())


@pytest.mark.parametrize("user_id", [777000, 1271266957, 1087968824, 136817688, 5434988373])
def test_internal_user_lookup_bootstraps_only_get_users_with_zero_hash(user_id: int) -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(user=UserIdentity(id=51)))
        requests: list[object] = []

        def remote(request: object) -> object:
            requests.append(request)
            return (types.User(id=user_id, access_hash=-71),)

        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), storage, remote)
        if user_id == 777000:
            await cache.remember_raw_entities(types.User(id=user_id, access_hash=70, min=True))
        for reference in (user_id, Peer(id=user_id, kind="user")):
            assert await cache.resolve_input_peer(reference) == types.InputPeerUser(user_id=user_id, access_hash=-71)
        assert requests == [functions.UsersGetUsers(id=(types.InputUser(user_id=user_id, access_hash=0),))]
        assert session_record_from_mapping(await storage.load() or {}).peers[0].access_hash == -71
        with pytest.raises(NotFound):
            await cache.resolve_input_peer(Peer(id=user_id, kind="channel"))
        assert len(requests) == 1

    run(scenario())


def test_internal_user_lookup_never_promotes_an_empty_or_unrelated_reply() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage()
        cache = PeerCache(
            ClientConfig(api_id=1, api_hash="offline"),
            storage,
            lambda _: (types.UserEmpty(id=0), types.User(id=9, access_hash=11)),
        )
        with pytest.raises(NotFound):
            await cache.resolve_input_peer(Peer(id=777000, kind="user"))
        assert not session_record_from_mapping(await storage.load() or {}).peers

    run(scenario())


def test_dialog_id_bounds_distinguish_channels_monoforums_and_secret_chats() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(user=UserIdentity(id=51, is_bot=True)))
        cache = PeerCache(
            ClientConfig(api_id=1, api_hash="offline"), storage, lambda request: pytest.fail(str(request))
        )
        assert await cache.resolve_input_peer(-999_999_999_999) == types.InputPeerChat(chat_id=999_999_999_999)
        for channel_id in (1, 997_852_516_352, 1_002_147_483_649, 3_000_000_000_000):
            assert await cache.resolve_input_peer(-(1_000_000_000_000 + channel_id)) == types.InputPeerChannel(
                channel_id=channel_id, access_hash=0
            )
        for value in (
            0,
            True,
            -1_000_000_000_000,
            -1_997_852_516_353,
            -2_000_000_000_000,
            -2_002_147_483_648,
            -4_000_000_000_001,
        ):
            with pytest.raises(NotFound):
                await cache.resolve_input_peer(value)
        assert input_peer_from_peer(Peer(id=0xFFFFFFFFFF, kind="user", access_hash=11)) == types.InputPeerUser(
            user_id=0xFFFFFFFFFF, access_hash=11
        )
        for peer in (
            Peer(id=0x10000000000, kind="user", access_hash=11),
            Peer(id=1_000_000_000_000, kind="chat"),
            Peer(id=1_000_000_000_000, kind="channel", access_hash=11),
            Peer(id=-5, kind="user"),
        ):
            with pytest.raises(NotFound):
                await cache.resolve_input_peer(peer)

    run(scenario())


@pytest.mark.parametrize("updates_enabled", [False, True])
def test_resolve_numeric_peer_seeds_dialog_cache_when_missing(updates_enabled: bool) -> None:
    async def scenario() -> None:
        storage = storage_with_record()
        sender = FakeSender(
            [
                types.MessagesDialogs(
                    dialogs=(),
                    messages=(),
                    chats=(),
                    users=(types.User(id=854158484, access_hash=484, username="EDM115"),),
                )
            ]
        )
        client = Client(
            ClientConfig(api_id=1, api_hash="hash", session_storage=storage), _updates_enabled=updates_enabled
        )
        client._sender = sender
        await client.connect()
        resolved = await client.resolve_peer("854158484")
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.MessagesGetDialogs)
        assert isinstance(request.offset_peer, types.InputPeerEmpty)
        assert request.limit == 100
        assert resolved == Peer(id=854158484, kind="user", access_hash=484)
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.peers[0].id == 854158484
        assert record.peers[0].access_hash == 484
        assert _full_observation_revision(record.peers[0]) == 1

    run(scenario())


def test_already_observed_dialog_reply_still_checks_the_originating_login() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(user=UserIdentity(id=51), auth_key=AuthKey(dc_id=2, key=AUTH_KEY))
        )
        replacement = SessionRecord(
            user=UserIdentity(id=52),
            auth_key=AuthKey(dc_id=2, key=AUTH_KEY),
            peers=(PeerCacheEntry(id=7, kind="user", access_hash=88),),
        )

        async def invoke(request: object) -> object:
            assert isinstance(request, functions.MessagesGetDialogs)
            cache._mark_observed(request)
            await storage.save(replacement)
            return types.MessagesDialogs(dialogs=(), messages=(), chats=(), users=(types.User(id=7, access_hash=77),))

        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), storage, invoke)
        with pytest.raises(Unauthorized, match="login changed"):
            await cache.resolve_peer(7)
        assert session_record_from_mapping(await storage.load() or {}) == replacement
        assert await cache.resolve_peer(7) == Peer(id=7, kind="user", access_hash=88)

    run(scenario())


def test_resolve_phone_and_encoded_channel_id_from_cache() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                peers=(
                    PeerCacheEntry(id=9, kind="user", access_hash=99, phone="+1 555 0100"),
                    PeerCacheEntry(id=1234567890, kind="channel", access_hash=44),
                )
            )
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        assert await client.resolve_peer("+15550100") == Peer(id=9, kind="user", access_hash=99)
        assert await client.resolve_peer("https://t.me/+15550100") == Peer(id=9, kind="user", access_hash=99)
        assert await client.resolve_peer("tg://resolve?phone=15550100") == Peer(id=9, kind="user", access_hash=99)
        assert await client.resolve_peer(-1001234567890) == Peer(id=1234567890, kind="channel", access_hash=44)
        await client._peer_cache.remember_raw_entities(types.User(id=10, min=True, access_hash=12))
        assert await client.resolve_peer_photo_location(10, 123, big=True) == types.InputPeerPhotoFileLocation(
            peer=types.InputPeerUser(user_id=10, access_hash=12), photo_id=123, big=True
        )

    run(scenario())


def test_resolve_peer_requires_cached_access_hash_for_users_and_channels() -> None:
    async def scenario() -> None:
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=InMemorySessionStorage()))
        with pytest.raises(Exception, match="access hash"):
            await client.resolve_peer(Peer(id=1, kind="user"))

    run(scenario())


def test_numeric_index_preserves_duplicate_kind_and_self_precedence() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                user=UserIdentity(id=7, access_hash=700),
                peers=(
                    PeerCacheEntry(id=7, kind="self", access_hash=70),
                    PeerCacheEntry(id=7, kind="user", access_hash=71),
                    PeerCacheEntry(id=7, kind="chat"),
                    PeerCacheEntry(id=7, kind="channel", access_hash=72),
                ),
            )
        )
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer(7) == Peer(id=7, kind="self", access_hash=71)
        assert await cache.resolve_peer(Peer(id=7, kind="user")) == Peer(id=7, kind="self", access_hash=71)
        assert await cache.resolve_peer(-7) == Peer(id=7, kind="chat")
        assert await cache.resolve_peer(-1_000_000_000_007) == Peer(id=7, kind="channel", access_hash=72)

    run(scenario())


def test_partial_same_key_merge_advances_updated_at_and_preserves_fields() -> None:
    old = datetime.now(UTC) - timedelta(days=2)
    new = datetime.now(UTC)
    current = PeerCacheEntry(
        id=7,
        kind="user",
        access_hash=77,
        username="Alice",
        phone="+1 555 0100",
        updated_at=old,
        raw={"first_name": "Alice", "usernames": ["AliceAlt"]},
    )
    partial = PeerCacheEntry(id=7, kind="user", updated_at=new, raw={"last_name": "Example"})
    assert _merge_entries((current,), (partial,)) == (
        PeerCacheEntry(
            id=7,
            kind="user",
            access_hash=77,
            username="Alice",
            phone="+1 555 0100",
            updated_at=new,
            raw={"first_name": "Alice", "usernames": ["AliceAlt"], "last_name": "Example"},
            username_observed_at={"alice": old, "alicealt": old},
        ),
    )


def test_full_entity_merge_clears_removed_username_and_phone() -> None:
    current = PeerCacheEntry(
        id=7, kind="user", access_hash=77, username="Alice", phone="+1 555 0100", raw={"usernames": ["AliceAlt"]}
    )
    authoritative = PeerCacheEntry(
        id=7, kind="user", access_hash=78, raw={"_miniproto_complete": True, "usernames": []}
    )

    merged = _merge_entries((current,), (authoritative,))[0]

    assert merged.username is None
    assert merged.phone is None
    assert merged.raw == {"_miniproto_complete": True, "usernames": [], "_miniproto_full_observation_revision": 1}


def test_raw_usernames_excludes_inactive_aliases() -> None:
    user = types.User(
        id=7,
        usernames=(
            types.Username(editable=False, active=False, username="old-name"),
            types.Username(editable=False, active=True, username="current-name"),
        ),
    )

    assert _raw_usernames(user) == ["current-name"]


def test_username_conflict_skips_stale_first_owner_and_returns_later_fresh_without_network() -> None:
    async def scenario() -> None:
        old = datetime.now(UTC) - timedelta(days=2)
        storage = InMemorySessionStorage(
            SessionRecord(
                peers=(
                    PeerCacheEntry(id=1, kind="user", access_hash=11, username="shared", updated_at=old),
                    PeerCacheEntry(id=2, kind="user", access_hash=22, username="shared"),
                )
            )
        )
        requests: list[object] = []

        def invoke(request: object) -> object:
            requests.append(request)
            raise AssertionError("fresh later owner must avoid network resolution")

        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, invoke)
        assert await cache.resolve_peer("@shared") == Peer(id=2, kind="user", access_hash=22)
        assert requests == []

    run(scenario())


def test_username_conflict_all_stale_resolves_network_once() -> None:
    async def scenario() -> None:
        old = datetime.now(UTC) - timedelta(days=2)
        storage = InMemorySessionStorage(
            SessionRecord(
                peers=(
                    PeerCacheEntry(id=1, kind="user", access_hash=11, username="shared", updated_at=old),
                    PeerCacheEntry(id=2, kind="user", access_hash=22, username="shared", updated_at=old),
                )
            )
        )
        requests: list[object] = []

        def invoke(request: object) -> object:
            requests.append(request)
            return types.ContactsResolvedPeer(
                peer=types.PeerUser(user_id=2), users=(types.User(id=2, access_hash=222, username="shared"),), chats=()
            )

        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, invoke)
        assert await cache.resolve_peer("@shared") == Peer(id=2, kind="user", access_hash=222)
        assert await cache.resolve_peer("@shared") == Peer(id=2, kind="user", access_hash=222)
        assert len(requests) == 1

    run(scenario())


def test_warm_kind_username_phone_and_numeric_lookups_do_not_reload_or_scan() -> None:
    async def scenario() -> None:
        storage = CountingSessionStorage(
            SessionRecord(
                peers=(PeerCacheEntry(id=7, kind="user", access_hash=77, username="Alice", phone="+1 555 0100"),)
            )
        )
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer(Peer(id=7, kind="user")) == Peer(id=7, kind="user", access_hash=77)
        warm_loads = storage.load_count
        warm_stats = cache.index_stats
        for reference in (7, "@alice", "+15550100", Peer(id=7, kind="user")):
            assert await cache.resolve_peer(reference) == Peer(id=7, kind="user", access_hash=77)
        assert storage.load_count == warm_loads
        assert cache.index_stats["rebuilds"] == warm_stats["rebuilds"]
        assert cache.index_stats["canonical_tuple_visits"] == warm_stats["canonical_tuple_visits"]

    run(scenario())


def test_committed_direct_merge_updates_indexes_without_full_rebuild() -> None:
    async def scenario() -> None:
        storage = CountingSessionStorage(SessionRecord(peers=(PeerCacheEntry(id=1, kind="user", access_hash=11),)))
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer(1) == Peer(id=1, kind="user", access_hash=11)
        warm_stats = cache.index_stats
        await cache.remember_raw_entities(types.User(id=2, access_hash=22, username="second", phone="+12025550102"))
        assert await cache.resolve_peer("@second") == Peer(id=2, kind="user", access_hash=22)
        assert cache.index_stats["rebuilds"] == warm_stats["rebuilds"]
        assert cache.index_stats["incremental_reconciliations"] == warm_stats["incremental_reconciliations"] + 1

    run(scenario())


def test_multi_entry_direct_merge_preserves_canonical_new_owner_order() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(peers=(PeerCacheEntry(id=1, kind="chat"),)))
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer(1) == Peer(id=1, kind="chat")
        incoming = tuple(
            PeerCacheEntry(id=peer_id, kind="user", access_hash=peer_id, username="shared") for peer_id in range(2, 22)
        )
        await cache._save_entries(incoming)
        assert await cache.resolve_peer("@shared") == Peer(id=2, kind="user", access_hash=2)
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert tuple(entry.id for entry in record.peers[1:]) == tuple(range(2, 22))

    run(scenario())


def test_same_id_self_then_user_incremental_merge_matches_canonical_order() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                peers=(PeerCacheEntry(id=7, kind="user", access_hash=700, username="previous", phone="+12025550700"),)
            )
        )
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer(7) == Peer(id=7, kind="user", access_hash=700)
        warm = dict(cache.index_stats)

        await cache._save_entries(
            (
                PeerCacheEntry(id=7, kind="self", access_hash=70, username="shared", phone="+12025550100"),
                PeerCacheEntry(id=7, kind="user", access_hash=71, username="shared", phone="+12025550100"),
            )
        )

        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert tuple((entry.kind, entry.id) for entry in record.peers) == (("self", 7),)
        assert await cache.resolve_peer("@shared") == Peer(id=7, kind="self", access_hash=71)
        assert await cache.resolve_peer("+12025550100") == Peer(id=7, kind="self", access_hash=71)
        assert await cache.resolve_peer(7) == Peer(id=7, kind="self", access_hash=71)
        assert await cache.resolve_peer(Peer(id=7, kind="user")) == Peer(id=7, kind="self", access_hash=71)
        assert cache.index_stats["rebuilds"] == warm["rebuilds"]
        assert cache.index_stats["canonical_tuple_visits"] == warm["canonical_tuple_visits"]

    run(scenario())


def test_same_id_user_then_self_incremental_merge_removes_user_canonically() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(peers=(PeerCacheEntry(id=1, kind="chat"),)))
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer(1) == Peer(id=1, kind="chat")
        warm = dict(cache.index_stats)

        await cache._save_entries(
            (
                PeerCacheEntry(id=7, kind="user", access_hash=71, username="shared", phone="+12025550100"),
                PeerCacheEntry(id=7, kind="self", access_hash=70, username="shared", phone="+12025550100"),
            )
        )

        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert tuple((entry.kind, entry.id) for entry in record.peers) == (("chat", 1), ("self", 7))
        assert await cache.resolve_peer("@shared") == Peer(id=7, kind="self", access_hash=70)
        assert await cache.resolve_peer("+12025550100") == Peer(id=7, kind="self", access_hash=70)
        assert await cache.resolve_peer(7) == Peer(id=7, kind="self", access_hash=70)
        assert cache.index_stats["rebuilds"] == warm["rebuilds"]
        assert cache.index_stats["canonical_tuple_visits"] == warm["canonical_tuple_visits"]

    run(scenario())


def test_username_owner_drop_promotes_next_durable_owner() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                peers=(
                    PeerCacheEntry(id=1, kind="user", access_hash=11, username="shared"),
                    PeerCacheEntry(id=2, kind="user", access_hash=22, username="shared"),
                )
            )
        )
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer("@shared") == Peer(id=1, kind="user", access_hash=11)
        warm = cache.index_stats
        await cache._save_entries(
            (PeerCacheEntry(id=1, kind="user", access_hash=11, username="renamed", raw={"usernames": ["renamed-alt"]}),)
        )
        assert await cache.resolve_peer("@shared") == Peer(id=2, kind="user", access_hash=22)
        assert cache.index_stats["rebuilds"] == warm["rebuilds"]
        assert cache.index_stats["canonical_tuple_visits"] == warm["canonical_tuple_visits"]

    run(scenario())


def test_phone_owner_change_promotes_next_durable_owner() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                peers=(
                    PeerCacheEntry(id=1, kind="user", access_hash=11, phone="+1 202 555 0100"),
                    PeerCacheEntry(id=2, kind="user", access_hash=22, phone="12025550100"),
                )
            )
        )
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer("+12025550100") == Peer(id=1, kind="user", access_hash=11)
        warm = cache.index_stats
        await cache._save_entries((PeerCacheEntry(id=1, kind="user", access_hash=11, phone="+1 202 555 0199"),))
        assert await cache.resolve_peer("+12025550100") == Peer(id=2, kind="user", access_hash=22)
        assert cache.index_stats["rebuilds"] == warm["rebuilds"]
        assert cache.index_stats["canonical_tuple_visits"] == warm["canonical_tuple_visits"]

    run(scenario())


def test_earlier_durable_key_acquiring_existing_alias_takes_precedence() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                peers=(
                    PeerCacheEntry(id=1, kind="user", access_hash=11, username="first"),
                    PeerCacheEntry(id=2, kind="user", access_hash=22, username="shared"),
                )
            )
        )
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer("@shared") == Peer(id=2, kind="user", access_hash=22)
        warm = dict(cache.index_stats)
        await cache._save_entries((PeerCacheEntry(id=1, kind="user", access_hash=11, username="shared"),))
        assert await cache.resolve_peer("@shared") == Peer(id=1, kind="user", access_hash=11)
        assert cache.index_stats["rebuilds"] == warm["rebuilds"]
        assert cache.index_stats["canonical_tuple_visits"] == warm["canonical_tuple_visits"]

    run(scenario())


def test_legacy_benchmark_username_lookup_skips_stale_duplicate_alias_owner() -> None:
    from tools.bench.benchmark_runtime_paths import _legacy_username_lookup

    now = datetime.now(UTC)
    record = SessionRecord(
        peers=(
            PeerCacheEntry(
                id=1, kind="user", access_hash=11, updated_at=now - timedelta(days=2), raw={"usernames": ["shared"]}
            ),
            PeerCacheEntry(id=2, kind="user", access_hash=22, updated_at=now, raw={"usernames": ["shared"]}),
        )
    )
    assert run(_legacy_username_lookup(record, "@shared")) == Peer(id=2, kind="user", access_hash=22)


def test_raw_username_strings_preserve_current_alias_semantics() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                peers=(
                    PeerCacheEntry(id=7, kind="user", access_hash=77, raw={"usernames": ["persisted-inactive-alias"]}),
                )
            )
        )
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer("@persisted-inactive-alias") == Peer(id=7, kind="user", access_hash=77)

    run(scenario())


def test_update_state_and_metadata_revisions_do_not_rebuild_peer_indexes() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(peers=(PeerCacheEntry(id=7, kind="user", access_hash=77),)))
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer(7) == Peer(id=7, kind="user", access_hash=77)
        warm = cache.index_stats

        def update_unrelated(payload):
            record = session_record_from_mapping(payload or {})
            return SessionRecord(
                dc_id=record.dc_id,
                auth_key=record.auth_key,
                dc_options=record.dc_options,
                user=record.user,
                update_state=UpdateState(pts=1),
                peers=record.peers,
                metadata={"updated": True},
            )

        await storage.mutate(update_unrelated)
        assert await cache.resolve_peer(7) == Peer(id=7, kind="user", access_hash=77)
        assert cache.index_stats == warm

    run(scenario())


def test_external_peer_and_auth_domain_mutations_rebuild_once() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(peers=(PeerCacheEntry(id=1, kind="user", access_hash=11),)))
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer(1) == Peer(id=1, kind="user", access_hash=11)
        warm = cache.index_stats

        def add_peer(payload):
            record = session_record_from_mapping(payload or {})
            return SessionRecord(
                dc_id=record.dc_id,
                auth_key=record.auth_key,
                dc_options=record.dc_options,
                user=record.user,
                update_state=record.update_state,
                peers=(*record.peers, PeerCacheEntry(id=2, kind="user", access_hash=22)),
                metadata=record.metadata,
            )

        await storage.mutate(add_peer)
        assert await cache.resolve_peer(2) == Peer(id=2, kind="user", access_hash=22)
        assert cache.index_stats["rebuilds"] == warm["rebuilds"] + 1
        after_peer = cache.index_stats

        def add_identity(payload):
            record = session_record_from_mapping(payload or {})
            return SessionRecord(
                dc_id=record.dc_id,
                auth_key=record.auth_key,
                dc_options=record.dc_options,
                user=UserIdentity(id=9, access_hash=99),
                update_state=record.update_state,
                peers=record.peers,
                metadata=record.metadata,
            )

        await storage.mutate(add_identity)
        assert (await cache.get_me()).id == 9
        assert cache.index_stats["rebuilds"] == after_peer["rebuilds"] + 1
        after_auth = cache.index_stats
        assert (await cache.get_me()).id == 9
        assert cache.index_stats == after_auth

    run(scenario())


def test_external_peer_commit_queued_between_ensure_and_direct_mutate_cannot_be_hidden() -> None:
    async def scenario() -> None:
        storage = InterleavingPeerStorage(SessionRecord(peers=(PeerCacheEntry(id=1, kind="user", access_hash=11),)))
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer(1) == Peer(id=1, kind="user", access_hash=11)
        warm = cache.index_stats
        storage.external_entry = PeerCacheEntry(id=2, kind="user", access_hash=22)
        await cache._save_entries((PeerCacheEntry(id=3, kind="user", access_hash=33),))
        assert await cache.resolve_peer(2) == Peer(id=2, kind="user", access_hash=22)
        assert await cache.resolve_peer(3) == Peer(id=3, kind="user", access_hash=33)
        assert cache.index_stats["rebuilds"] == warm["rebuilds"] + 1
        assert cache.index_stats["incremental_reconciliations"] == warm["incremental_reconciliations"]

    run(scenario())


def test_cancelled_post_commit_peer_merge_marks_indexes_stale_then_rebuilds() -> None:
    async def scenario() -> None:
        storage = PostCommitCancellationStorage(
            SessionRecord(peers=(PeerCacheEntry(id=1, kind="user", access_hash=11),))
        )
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer(1) == Peer(id=1, kind="user", access_hash=11)
        warm = cache.index_stats
        task = asyncio.create_task(cache._save_entries((PeerCacheEntry(id=2, kind="user", access_hash=22),)))
        await storage.committed.wait()
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task
        assert cache.index_stats == warm
        assert await cache.resolve_peer(2) == Peer(id=2, kind="user", access_hash=22)
        assert cache.index_stats["rebuilds"] == warm["rebuilds"] + 1
        assert await cache.resolve_peer(2) == Peer(id=2, kind="user", access_hash=22)
        assert cache.index_stats["rebuilds"] == warm["rebuilds"] + 1

    run(scenario())


def test_client_identity_and_passive_observations_leave_peer_indexes_cold_until_requested() -> None:
    async def scenario() -> None:
        backend = InMemorySessionStorage(
            SessionRecord(
                dc_id=2,
                auth_key=AuthKey(dc_id=2, key=AUTH_KEY),
                user=UserIdentity(id=51, username="old"),
                peers=(PeerCacheEntry(id=7, kind="user", access_hash=77),),
            )
        )
        client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=backend))
        cache = client._peer_cache
        assert (await client.get_me()).username == "old"
        await cache.remember_raw_entities(types.User(id=51, self_=True, username="new", access_hash=511))
        assert (await client.get_me()).username == "new"
        assert cache.index_stats["canonical_tuple_visits"] == 0
        assert await client.resolve_peer("@new") == Peer(id=51, kind="self", access_hash=511)
        assert await client.resolve_peer(7) == Peer(id=7, kind="user", access_hash=77)
        assert cache.index_stats["canonical_tuple_visits"] == 2
        await client._storage.save(SessionRecord(user=UserIdentity(id=52), peers=()))
        with pytest.raises(Unauthorized, match="authorized session"):
            await client.get_me()

    run(scenario())


def test_cold_client_observation_queued_at_login_change_cannot_publish_old_peers() -> None:
    async def scenario() -> None:
        original = SessionRecord(dc_id=2, user=UserIdentity(id=51), auth_key=AuthKey(dc_id=2, key=AUTH_KEY))
        backend = InMemorySessionStorage(original)
        client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=backend))
        cache = client._peer_cache
        async with client._storage._lock:
            pending = asyncio.create_task(cache.remember_raw_entities(types.User(id=7, access_hash=77)))
            await asyncio.sleep(0)
            cache._invalidate_login()
        with pytest.raises(Unauthorized, match="login changed"):
            await pending
        assert session_record_from_mapping(await backend.load() or {}) == original

    run(scenario())


def test_client_peer_observation_reloads_changes_from_another_sqlite_handle(tmp_path: Path) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        first = EncryptedSQLiteSessionStorage(path, key=b"offline-test-peer-key")
        second = EncryptedSQLiteSessionStorage(path, key=b"offline-test-peer-key")
        try:
            await first.save(SessionRecord(peers=(PeerCacheEntry(id=7, kind="user", access_hash=77),)))
            client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=first))
            cache = client._peer_cache
            assert await cache.resolve_peer(7) == Peer(id=7, kind="user", access_hash=77)
            await second.save(
                SessionRecord(
                    peers=(
                        PeerCacheEntry(id=7, kind="user", access_hash=177),
                        PeerCacheEntry(id=8, kind="user", access_hash=188, username="another"),
                    ),
                    metadata={"external": True},
                )
            )
            await cache.remember_raw_entities(types.User(id=9, access_hash=199))
            assert await cache.resolve_peer(7) == Peer(id=7, kind="user", access_hash=177)
            assert await cache.resolve_peer("@another") == Peer(id=8, kind="user", access_hash=188)
            assert await cache.resolve_peer(9) == Peer(id=9, kind="user", access_hash=199)
            durable = session_record_from_mapping(await second.load() or {})
            assert [entry.id for entry in durable.peers] == [7, 8, 9]
            assert durable.metadata == {"external": True}
        finally:
            await first.close()
            await second.close()

    run(scenario())


def test_warm_client_peer_lookups_never_call_cached_storage_load() -> None:
    async def scenario() -> None:
        backend = InMemorySessionStorage(
            SessionRecord(
                peers=(PeerCacheEntry(id=7, kind="user", access_hash=77, username="alice", phone="+12025550100"),)
            )
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=backend))
        storage = client._storage
        original_load = storage._load_peer_record
        calls = 0

        async def counting_load(default_dc_id: int):
            nonlocal calls
            calls += 1
            return await original_load(default_dc_id)

        async def unexpected_full_load():
            raise AssertionError("peer lookups should not materialize a public session snapshot")

        storage_handle: Any = storage
        storage_handle._load_peer_record = counting_load
        storage_handle.load = unexpected_full_load
        assert await client.resolve_peer(7) == Peer(id=7, kind="user", access_hash=77)
        warm_calls = calls
        for reference in ("@alice", "+12025550100", Peer(id=7, kind="user"), 7):
            assert await client.resolve_peer(reference) == Peer(id=7, kind="user", access_hash=77)
        assert calls == warm_calls == 1

    run(scenario())


def test_concurrent_cold_lookup_and_merge_publish_one_consistent_index() -> None:
    async def scenario() -> None:
        storage = PausingLoadStorage(SessionRecord(peers=(PeerCacheEntry(id=1, kind="user", access_hash=11),)))
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        lookup = asyncio.create_task(cache.resolve_peer(1))
        await storage.load_started.wait()
        merge = asyncio.create_task(
            cache._save_entries(
                (PeerCacheEntry(id=2, kind="user", access_hash=22, username="second", phone="+12025550102"),)
            )
        )
        await asyncio.sleep(0)
        storage.release_load.set()
        assert await lookup == Peer(id=1, kind="user", access_hash=11)
        await merge
        assert await cache.resolve_peer(2) == Peer(id=2, kind="user", access_hash=22)
        assert await cache.resolve_peer("@second") == Peer(id=2, kind="user", access_hash=22)
        assert await cache.resolve_peer("+12025550102") == Peer(id=2, kind="user", access_hash=22)

    run(scenario())


def test_failed_peer_mutation_does_not_publish_incoming_indexes() -> None:
    async def scenario() -> None:
        storage = FailingMutationStorage(SessionRecord(peers=(PeerCacheEntry(id=1, kind="user", access_hash=11),)))
        cache = PeerCache(ClientConfig(api_id=1, api_hash="hash"), storage, lambda _: ())
        assert await cache.resolve_peer(1) == Peer(id=1, kind="user", access_hash=11)
        warm = cache.index_stats
        storage.fail_mutation = True
        with pytest.raises(RuntimeError, match="pre-commit"):
            await cache._save_entries((PeerCacheEntry(id=2, kind="user", access_hash=22),))
        with pytest.raises(Exception, match="access hash"):
            await cache.resolve_peer(Peer(id=2, kind="user"))
        assert await cache.resolve_peer(1) == Peer(id=1, kind="user", access_hash=11)
        assert cache.index_stats == warm

    run(scenario())


def test_peer_merge_keeps_full_revision_through_partials_without_mutating_inputs() -> None:
    revision_key = "_miniproto_full_observation_revision"
    current = PeerCacheEntry(id=71, kind="user", username="current", raw={"_miniproto_complete": True, revision_key: 7})
    partial = PeerCacheEntry(
        id=71, kind="user", raw={"_miniproto_complete": False, "first_name": "Partial", revision_key: 999}
    )
    full = PeerCacheEntry(
        id=71, kind="user", username="replacement", raw={"_miniproto_complete": True, revision_key: 999}
    )
    snapshots = tuple(dict(entry.raw or {}) for entry in (current, partial, full))
    merged_partial = merge_peer_entry(current, partial)
    assert merged_partial.raw is not None and merged_partial.raw[revision_key] == 7
    merged_full = merge_peer_entry(merged_partial, full)
    assert merged_full.raw is not None and merged_full.raw[revision_key] == 8
    assert merged_full.username == "replacement"
    assert "first_name" not in merged_full.raw
    assert tuple(dict(entry.raw or {}) for entry in (current, partial, full)) == snapshots


ALIAS_TTL_STORAGE_KEY = b"offline-alias-ttl-fixture-key"


# fmt: off
@pytest.mark.parametrize("kind", ["user", "channel"])
@pytest.mark.parametrize("route", ["direct", "updates"])
@pytest.mark.parametrize("reload", [False, True], ids=["warm", "reload"])
def test_partial_metadata_cannot_extend_alias_ttl_after_reassignment(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, kind: Literal["user", "channel"], route: str, reload: bool) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key=ALIAS_TTL_STORAGE_KEY)
        old = datetime.now(UTC) - timedelta(days=2)
        initial = PeerCacheEntry(id=71, kind=kind, access_hash=710, username="Primary", updated_at=old, raw={"_miniproto_complete": True, "usernames": ["Secondary"]})
        await storage.save(SessionRecord(peers=(initial,)))
        requests: list[str] = []

        async def remote(request: object) -> object:
            assert isinstance(request, functions.ContactsResolveUsername)
            requests.append(request.username)
            new_id = 99 if request.username == "primary" else 100
            return types.ContactsResolvedPeer(peer=types.PeerUser(user_id=new_id), users=(types.User(id=new_id, access_hash=new_id * 10, username=request.username),), chats=())

        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)
        cache = PeerCache(config, storage, remote)
        manager = UpdateManager(config, storage, remote)

        class ObservationClock:
            moment: datetime | None = old + timedelta(hours=1)

            @classmethod
            def now(cls, tz: object) -> datetime:
                del tz
                return datetime.now(UTC) if cls.moment is None else cls.moment

        monkeypatch.setattr(peers_module, "datetime", ObservationClock)
        try:
            for alias in ("primary", "secondary"):
                assert await cache.resolve_peer(f"@{alias}") == Peer(id=71, kind=kind, access_hash=710)
            ObservationClock.moment = None
            for name in ("First partial", "Second partial"):
                entity = types.User(id=71, access_hash=999, min=True, first_name=name) if kind == "user" else types.Channel(id=71, access_hash=999, min=True, title=name, photo=types.ChatPhotoEmpty(), date=100)
                if route == "direct":
                    await cache.remember_raw_entities(entity)
                else:
                    await manager.handle_raw_update(types.Updates(updates=(), users=(entity,) if kind == "user" else (), chats=(entity,) if kind == "channel" else (), date=100, seq=0))
            record = session_record_from_mapping(await storage.load() or {})
            retained = record.peers[0]
            assert retained.updated_at > old + timedelta(days=1)
            if kind == "channel":
                assert retained.username is None
                assert retained.raw is not None and retained.raw["usernames"] == []
                assert retained.username_observed_at == {}
            else:
                assert retained.username_observed_at == {"primary": old, "secondary": old}
            assert await cache.resolve_peer(Peer(id=71, kind=kind)) == Peer(id=71, kind=kind, access_hash=710)
            for alias in ("primary", "secondary"):
                assert _find_username_entry(record.peers, alias) is None
            if reload:
                await storage.close()
                storage = EncryptedSQLiteSessionStorage(path, key=ALIAS_TTL_STORAGE_KEY)
                cache = PeerCache(config, storage, remote)
            for alias, new_id in (("primary", 99), ("secondary", 100)):
                for _ in range(2):
                    assert await cache.resolve_peer(f"@{alias}") == Peer(id=new_id, kind="user", access_hash=new_id * 10)
            assert requests == ["primary", "secondary"]
        finally:
            await storage.close()

    event_loop.run(scenario())


@pytest.mark.parametrize(("age", "fresh"), [(timedelta(microseconds=-1), False), (timedelta(0), True), (timedelta(hours=24) - timedelta(microseconds=1), True), (timedelta(hours=24), True), (timedelta(hours=24) + timedelta(microseconds=1), False)])
@pytest.mark.parametrize("alias", ["primary", "secondary"])
def test_alias_ttl_boundaries_match_for_record_and_index_lookup(monkeypatch: pytest.MonkeyPatch, age: timedelta, fresh: bool, alias: str) -> None:
    now = datetime(2026, 10, 16, 12, tzinfo=UTC)

    class LookupClock:
        @staticmethod
        def now(tz: object) -> datetime:
            del tz
            return now

    monkeypatch.setattr(peers_module, "datetime", LookupClock)
    observed = now - age
    entry = PeerCacheEntry(id=71, kind="user", access_hash=710, username="Primary", updated_at=now, raw={"usernames": ["Secondary"]}, username_observed_at={"primary": observed, "secondary": observed})
    assert _find_username_entry((entry,), f"https://t.me/{alias.upper()}") == (entry if fresh else None)

    async def scenario() -> None:
        requests: list[str] = []

        async def remote(request: object) -> object:
            assert isinstance(request, functions.ContactsResolveUsername)
            requests.append(request.username)
            return types.ContactsResolvedPeer(peer=types.PeerUser(user_id=99), users=(types.User(id=99, access_hash=990, username=alias),), chats=())

        storage = InMemorySessionStorage(SessionRecord(peers=(entry,)))
        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), storage, remote)
        assert await cache.resolve_peer(f"@{alias}") == Peer(id=71 if fresh else 99, kind="user", access_hash=710 if fresh else 990)
        assert requests == ([] if fresh else [alias])

    event_loop.run(scenario())


def test_partial_confirmation_only_refreshes_the_aliases_actually_observed(monkeypatch: pytest.MonkeyPatch) -> None:
    old = datetime(2026, 10, 12, 12, tzinfo=UTC)
    first = old + timedelta(days=2)
    second = first + timedelta(hours=1)
    current = PeerCacheEntry(id=71, kind="user", access_hash=700, username="Primary", updated_at=old, raw={"_miniproto_complete": True, "usernames": ["Secondary"]})
    primary = merge_peer_entry(current, PeerCacheEntry(id=71, kind="user", username="PRIMARY", updated_at=first))
    assert primary.username_observed_at == {"primary": first, "secondary": old}
    assert primary.updated_at == first

    class LookupClock:
        @staticmethod
        def now(tz: object) -> datetime:
            del tz
            return first

    monkeypatch.setattr(peers_module, "datetime", LookupClock)
    assert _find_username_entry((primary,), "primary") == primary
    assert _find_username_entry((primary,), "secondary") is None

    async def scenario() -> None:
        requests: list[str] = []

        async def remote(request: object) -> object:
            assert isinstance(request, functions.ContactsResolveUsername)
            requests.append(request.username)
            return types.ContactsResolvedPeer(peer=types.PeerUser(user_id=99), users=(types.User(id=99, access_hash=990, username="secondary"),), chats=())

        storage = InMemorySessionStorage(SessionRecord(peers=(primary,)))
        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), storage, remote)
        assert await cache.resolve_peer("@primary") == Peer(id=71, kind="user", access_hash=700)
        assert await cache.resolve_peer("@secondary") == Peer(id=99, kind="user", access_hash=990)
        assert requests == ["secondary"]

    event_loop.run(scenario())
    secondary = merge_peer_entry(primary, PeerCacheEntry(id=71, kind="user", updated_at=second, raw={"usernames": ["Secondary"]}))
    assert secondary.username_observed_at == {"primary": first, "secondary": second}
    assert secondary.updated_at == second
    cursor = UpdateCursor(entities=(entity_reference_from_peer(primary),)).with_entities((EntityReference(id=71, kind="user", title="New title", updated_at=second),))
    projected = cursor.entities[0].to_peer_cache_entry()
    assert projected.username_observed_at == {"primary": first, "secondary": old}
    assert projected.updated_at == second
    assert projected.raw is not None and projected.raw["usernames"] == ["Secondary"]


@pytest.mark.parametrize("replacement", [False, True], ids=["remove", "replace"])
def test_full_observation_replaces_aliases_and_confirmation_times(replacement: bool) -> None:
    old = datetime(2026, 10, 12, 12, tzinfo=UTC)
    new = old + timedelta(days=2)
    current = PeerCacheEntry(id=71, kind="user", username="oldprimary", updated_at=old, raw={"_miniproto_complete": True, "usernames": ["oldsecondary"]})
    incoming = EntityReference(id=71, kind="user", username="newprimary" if replacement else None, usernames=("newsecondary",) if replacement else (), complete=True, updated_at=new)
    merged = UpdateCursor(entities=(entity_reference_from_peer(current),)).with_entities((incoming,)).entities[0].to_peer_cache_entry()
    assert merged.username == ("newprimary" if replacement else None)
    assert merged.username_observed_at == ({"newprimary": new, "newsecondary": new} if replacement else {})
    assert merged.raw == {"_miniproto_complete": True, "_miniproto_full_observation_revision": 2, "usernames": ["newsecondary"] if replacement else []}


def test_alias_times_survive_mapping_storage_and_cursor_projection() -> None:
    observed = datetime(2026, 10, 12, 14, 30, tzinfo=timezone(timedelta(hours=2)))
    entry = PeerCacheEntry(id=71, kind="user", username="Primary", updated_at=observed + timedelta(days=2), raw={"_miniproto_complete": True, "usernames": ["Secondary"]}, username_observed_at={"@PRIMARY": observed, "https://t.me/Secondary": observed.replace(tzinfo=None), "unowned": observed})
    expected = {"primary": observed, "secondary": datetime(2026, 10, 12, 14, 30, tzinfo=UTC)}
    assert entry.username_observed_at == expected
    record = SessionRecord(peers=(entry,))
    for restored in (session_record_from_mapping(session_record_to_mapping(record)), session_record_from_mapping(deserialize_session_data(serialize_session_data(record)))):
        assert restored.peers[0].username_observed_at == expected
        projected = UpdateCursor.from_record(restored).entities[0].to_peer_cache_entry()
        assert projected.username_observed_at == expected
        assert projected.updated_at == entry.updated_at


@pytest.mark.parametrize("stored_times", [None, {}], ids=["legacy-missing", "explicit-empty"])
def test_old_or_unverified_records_require_resolution_without_losing_numeric_peers(stored_times: dict[str, datetime] | None) -> None:
    async def scenario() -> None:
        raw_peer: dict[str, object] = {"id": 71, "kind": "user", "access_hash": 710, "username": "primary", "updated_at": datetime.now(UTC), "raw": {"_miniproto_complete": True, "usernames": ["secondary"]}}
        if stored_times is not None:
            raw_peer["username_observed_at"] = stored_times
        record = session_record_from_mapping({"peers": [raw_peer]})
        assert record.peers[0].username_observed_at == {}
        projected = UpdateCursor.from_record(record).with_entities((EntityReference(id=71, kind="user", title="Partial"),)).entities[0].to_peer_cache_entry()
        assert projected.username_observed_at == {}
        restored = session_record_from_mapping(deserialize_session_data(serialize_session_data(SessionRecord(peers=(projected,)))))
        assert restored.peers[0].username_observed_at == {}
        requests: list[str] = []

        async def remote(request: object) -> object:
            assert isinstance(request, functions.ContactsResolveUsername)
            requests.append(request.username)
            return types.ContactsResolvedPeer(peer=types.PeerUser(user_id=99), users=(types.User(id=99, access_hash=990, username=request.username),), chats=())

        storage = InMemorySessionStorage(restored)
        cache = PeerCache(ClientConfig(api_id=1, api_hash="offline"), storage, remote)
        assert await cache.resolve_peer(71) == Peer(id=71, kind="user", access_hash=710)
        for alias in ("primary", "secondary"):
            assert _find_username_entry(restored.peers, alias) is None
            assert await cache.resolve_peer(f"@{alias}") == Peer(id=99, kind="user", access_hash=990)
        assert requests == ["primary", "secondary"]

    event_loop.run(scenario())
