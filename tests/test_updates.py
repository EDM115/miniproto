from __future__ import annotations

import asyncio
from datetime import UTC, datetime
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Literal

import pytest
from tools.bench.fake_mtproto import FakeMTProtoServer

from miniproto import (
    AuthKey,
    Client,
    ClientConfig,
    DCOption,
    EncryptedSQLiteSessionStorage,
    InMemorySessionStorage,
    NewMessage,
    SessionRecord,
    TransportConfig,
    encode_file_id,
    event_loop,
)
from miniproto.config import UpdateQueueOverflowPolicy
from miniproto.errors import ClientDisconnected, FloodWait, NotFound, RpcError
from miniproto.invoke import _innermost_request
from miniproto.mtproto.codec import MessageContainer, MessageContainerItem, RpcResult
from miniproto.peers import PeerCache
from miniproto.raw import functions, types
from miniproto.session.models import PeerCacheEntry, UpdateState, UserIdentity, session_record_from_mapping
from miniproto.session.storage import SessionPayload
from miniproto.tl.codec import decode_object
from miniproto.types import Message, Peer, Update
from miniproto.updates.manager import UpdateManager, filter_logged_out_updates
from miniproto.updates.state import EntityReference, UpdateCursor, merge_peer_cache_entries

AUTH_KEY = b"u" * 256


class MutationOnlySessionStorage(InMemorySessionStorage):
    async def save(self, data: SessionPayload) -> None:
        del data
        raise AssertionError("update persistence must use atomic mutate")


def run(coro):
    return event_loop.run(coro)


class FakeUpdateClient(Client):
    def __init__(self, config: ClientConfig, responses: list[object] | None = None) -> None:
        super().__init__(config)
        self.responses = responses or []
        self.update_requests: list[object] = []

    async def invoke(
        self,
        raw_request: object,
        *,
        request_timeout: float | None = None,
        flood_sleep_threshold: int | None = None,
        retry: bool | None = None,
        refresh_file_references: bool = True,
        quick_ack: bool = False,
        quick_ack_callback: object | None = None,
    ) -> object:
        del quick_ack, quick_ack_callback, refresh_file_references
        self.update_requests.append(raw_request)
        if not self.responses:
            raise AssertionError("fake update client has no queued invoke response")
        response = self.responses.pop(0)
        if isinstance(response, BaseException):
            raise response
        return response


def storage_with_state(*, pts: int = 0, qts: int = 0, seq: int = 0, date: int = 1) -> InMemorySessionStorage:
    return InMemorySessionStorage(
        SessionRecord(update_state=UpdateState(pts=pts, qts=qts, seq=seq, date=datetime.fromtimestamp(date, UTC)))
    )


def storage_with_channel_state(*, channel_id: int = 123, pts: int = 10) -> InMemorySessionStorage:
    return InMemorySessionStorage(
        SessionRecord(
            peers=(PeerCacheEntry(id=channel_id, kind="channel", access_hash=999),),
            metadata={
                "updates": {
                    "channels": {str(channel_id): {"pts": pts, "date": datetime.fromtimestamp(50, UTC).isoformat()}}
                }
            },
        )
    )


def raw_message(message_id: int, text: str, *, user_id: int = 42, date: int = 100) -> types.Message:
    return types.Message(id=message_id, peer_id=types.PeerUser(user_id=user_id), date=date, message=text)


def raw_channel_message(message_id: int, text: str, *, channel_id: int = 123, date: int = 100) -> types.Message:
    return types.Message(id=message_id, peer_id=types.PeerChannel(channel_id=channel_id), date=date, message=text)


def short_message(
    message_id: int, text: str, *, user_id: int = 42, pts: int = 1, pts_count: int = 1, date: int = 100
) -> types.UpdateShortMessage:
    return types.UpdateShortMessage(
        id=message_id, user_id=user_id, message=text, pts=pts, pts_count=pts_count, date=date
    )


def public_message(text: str, *, message_id: int = 1) -> NewMessage:
    return NewMessage(
        message=Message(id=message_id, peer=Peer(id=42, kind="user"), text=text, date=datetime.fromtimestamp(100, UTC))
    )


def test_short_update_normalization_persists_state_and_duplicate_window() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10, qts=3, seq=7, date=50)
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        await client.connect()
        await client._handle_raw_update(short_message(101, "hello", pts=11, date=101))
        iterator = client.iter_updates()
        event = await anext(iterator)
        assert isinstance(event, NewMessage)
        assert event.message is not None
        assert event.message.text == "hello"
        assert event.message.peer == Peer(id=42, kind="user")
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.update_state.pts == 11
        assert record.update_state.qts == 3
        assert record.update_state.seq == 7
        assert record.metadata["updates"]["recent_update_keys"]
        await client.disconnect()

    run(scenario())


def test_update_manager_persists_with_atomic_mutation_and_preserves_auth() -> None:
    async def scenario() -> None:
        auth_key = AuthKey(dc_id=2, key=AUTH_KEY, key_id=123)
        storage = MutationOnlySessionStorage(SessionRecord(dc_id=2, auth_key=auth_key, metadata={"kept": True}))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        await client._update_manager.handle_raw_update(short_message(101, "hello", pts=1, date=101))
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.auth_key == auth_key
        assert record.metadata["kept"] is True
        assert record.update_state.pts == 1

    run(scenario())


def test_duplicate_updates_are_not_emitted_twice() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10)
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        await client.connect()
        raw_update = short_message(101, "once", pts=11, date=101)
        iterator = client.iter_updates()
        await client._handle_raw_update(raw_update)
        first = await anext(iterator)
        assert isinstance(first, NewMessage)
        await client._handle_raw_update(raw_update)
        with pytest.raises(TimeoutError):
            await asyncio.wait_for(anext(iterator), timeout=0.01)
        await client.disconnect()

    run(scenario())


# fmt: off
@pytest.mark.parametrize("difference", [False, True])
def test_channel_message_duplicate_keys_keep_independent_message_boxes(difference: bool) -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(update_state=UpdateState(pts=10), peers=(PeerCacheEntry(id=123, kind="channel", access_hash=100), PeerCacheEntry(id=456, kind="channel", access_hash=200)), metadata={"updates": {"channels": {"123": {"pts": 1}, "456": {"pts": 1}}}} if difference else {}))
        messages = (raw_channel_message(7, "first", channel_id=123), raw_channel_message(7, "second", channel_id=456))
        responses: list[object] = [types.UpdatesChannelDifference(final=True, pts=2, new_messages=(message,), other_updates=(), chats=(), users=()) for message in messages] if difference else []
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage), responses)
        manager = client._update_manager
        delivered: list[NewMessage] = []
        manager.on(NewMessage, delivered.append)
        if difference:
            updates = tuple(types.UpdateDeleteChannelMessages(channel_id=channel_id, messages=(55,), pts=3, pts_count=1) for channel_id in (123, 456))
        else:
            updates = (types.Updates(updates=tuple(types.UpdateNewChannelMessage(message=message, pts=1, pts_count=1) for message in messages), chats=(), users=(), date=100, seq=0),)

        for update in updates:
            await manager.handle_raw_update(update)
            await manager.handle_raw_update(update)

        assert len(delivered) == 2
        received = []
        for event in delivered:
            assert isinstance(event, NewMessage)
            assert event.message is not None
            received.append((event.message.peer.id, event.message.id, event.message.text))
        assert received == [(123, 7, "first"), (456, 7, "second")]
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.update_state.pts == 10
        assert {key: value["pts"] for key, value in record.metadata["updates"]["channels"].items()} == {"123": 3 if difference else 1, "456": 3 if difference else 1}
        if difference:
            assert len(client.update_requests) == 2
            for request, channel_id in zip(client.update_requests, (123, 456), strict=True):
                assert isinstance(request, functions.UpdatesGetChannelDifference)
                assert request.channel.channel_id == channel_id
                assert request.pts == 1
        else:
            assert client.update_requests == []

    run(scenario())


def test_channel_identity_alone_does_not_deduplicate_unordered_updates() -> None:
    async def scenario() -> None:
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage_with_state()))
        manager = client._update_manager
        delivered: list[Update] = []
        manager.on(Update, delivered.append)
        updates = (types.UpdateChannel(channel_id=123), types.UpdateChannel(channel_id=123))
        for update in updates:
            await manager.handle_raw_update(update)
        assert [event.raw for event in delivered] == list(updates)

    run(scenario())


def test_mutable_notifications_and_repeated_actions_follow_envelope_sequence_across_restart() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(metadata={"updates": {"recent_update_keys": ["UpdateBotInlineSend|id:abc", "UpdateChannelMessageViews|id:42|channel:7"]}}))
        actions = (
            types.UpdateChannelMessageViews(channel_id=7, id=42, views=10),
            types.UpdateChannelMessageViews(channel_id=7, id=42, views=11),
            types.UpdateBotInlineSend(user_id=99, query="alice", id="abc"),
            types.UpdateBotInlineSend(user_id=101, query="bob", id="abc"),
            types.UpdateBotInlineSend(user_id=101, query="bob", id="abc"),
        )
        envelopes = [types.Updates(updates=(action,), users=(), chats=(), seq=i, date=100+i) for i, action in enumerate(actions, 1)]
        delivered: list[Update] = []
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client.on(Update, delivered.append)
        for envelope in envelopes[:4]:
            await client._handle_raw_update(envelope)
            await client._handle_raw_update(envelope)
        assert [event.raw for event in delivered] == list(actions[:4])
        restored = InMemorySessionStorage(await storage.load())
        second = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=restored))
        second.on(Update, delivered.append)
        await second._handle_raw_update(envelopes[3])
        await second._handle_raw_update(envelopes[4])
        assert [event.raw for event in delivered] == list(actions)
        record = session_record_from_mapping(await restored.load() or {})
        assert record.update_state.seq == 5
        assert record.metadata["updates"]["recent_update_keys"] == []

    run(scenario())


def test_zero_count_pts_updates_preserve_payload_identity_and_persist_before_delivery() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(update_state=UpdateState(pts=10), metadata={"updates": {"recent_update_keys": ["UpdateReadHistoryInbox|pts:10"]}}))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        manager = client._update_manager
        delivered: list[Update] = []

        async def receive(event: Update) -> None:
            loaded = await storage.load()
            assert loaded is not None
            record = session_record_from_mapping(loaded)
            assert record.update_state.pts == 10
            assert len(record.metadata["updates"]["recent_update_keys"]) == len(delivered) + 1
            delivered.append(event)

        manager.on(Update, receive)
        updates = tuple(types.UpdateReadHistoryInbox(peer=types.PeerUser(user_id=user_id), max_id=max_id, still_unread_count=unread, pts=10, pts_count=0) for user_id, max_id, unread in ((42, 8, 2), (77, 8, 2), (42, 9, 1), (42, 9, 0)))
        for update in updates:
            await manager.handle_raw_update(update)
            await manager.handle_raw_update(types.UpdateReadHistoryInbox.deserialize(update.serialize()))

        assert [event.raw for event in delivered] == list(updates)
        persisted = await storage.load()
        reopened = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=InMemorySessionStorage(persisted)))
        replayed: list[Update] = []
        reopened._update_manager.on(Update, replayed.append)
        await reopened._update_manager.handle_raw_update(types.UpdateReadHistoryInbox.deserialize(updates[0].serialize()))
        fresh = types.UpdateReadHistoryInbox(peer=types.PeerUser(user_id=42), max_id=10, still_unread_count=0, pts=10, pts_count=0)
        await reopened._update_manager.handle_raw_update(fresh)
        assert [event.raw for event in replayed] == [fresh]
        assert client.update_requests == reopened.update_requests == []

    run(scenario())


@pytest.mark.parametrize("pts", [9, 10, 11])
def test_channel_read_updates_default_missing_pts_count_to_zero(pts: int) -> None:
    async def scenario() -> None:
        storage = storage_with_channel_state(pts=10)
        responses: list[object] = [types.UpdatesChannelDifferenceEmpty(final=True, pts=11)] if pts == 11 else []
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage), responses)
        manager = client._update_manager
        delivered: list[Update] = []
        manager.on(Update, delivered.append)
        updates = tuple(types.UpdateReadChannelInbox(channel_id=123, max_id=max_id, still_unread_count=unread, pts=pts) for max_id, unread in ((7, 1), (8, 0)))

        for update in updates:
            await manager.handle_raw_update(update)
            await manager.handle_raw_update(types.UpdateReadChannelInbox.deserialize(update.serialize()))

        assert [event.raw for event in delivered] == (list(updates) if pts >= 10 else [])
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.update_state.pts == 0
        assert record.metadata["updates"]["channels"]["123"]["pts"] == max(10, pts)
        if pts == 11:
            assert len(client.update_requests) == 1
            request = client.update_requests[0]
            assert isinstance(request, functions.UpdatesGetChannelDifference)
            assert request.pts == 10
        else:
            assert client.update_requests == []

    run(scenario())


@pytest.mark.parametrize(("origin", "notification_pts", "stored_pts"), [("direct", None, 10), ("container", 12, 10), ("difference", 10, 10), ("recovery", 12, None), ("direct", 12, 0), ("mixed", 12, None)])
def test_channel_too_long_requests_recovery_instead_of_applying_pts(origin: str, notification_pts: int | None, stored_pts: int | None) -> None:
    async def scenario() -> None:
        storage = storage_with_channel_state(pts=stored_pts) if stored_pts is not None else InMemorySessionStorage(SessionRecord(peers=(PeerCacheEntry(id=123, kind="channel", access_hash=999),)))
        notification = types.UpdateChannelTooLong(channel_id=123, pts=notification_pts)
        difference = types.UpdatesDifference(new_messages=(), new_encrypted_messages=(), other_updates=(notification,), chats=(), users=(), state=types.UpdatesState(pts=0, qts=0, date=100, seq=0, unread_count=0))
        recovered_message = raw_channel_message(7, "recovered")
        channel_difference = types.UpdatesChannelDifference(final=True, pts=13, new_messages=(recovered_message,), other_updates=(), chats=(), users=())
        responses: list[object] = [types.UpdatesState(pts=1, qts=0, seq=0, date=100, unread_count=0), difference, channel_difference] if origin == "recovery" else [channel_difference]
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage), responses)
        manager = client._update_manager
        delivered: list[Update] = []
        manager.on(Update, delivered.append)
        trailing_read = types.UpdateReadChannelInbox(channel_id=123, max_id=7, still_unread_count=0, pts=13)
        if origin == "direct":
            raw = notification
        elif origin in {"container", "mixed"}:
            raw = types.Updates(updates=(notification, trailing_read) if origin == "mixed" else (notification,), chats=(), users=(), date=100, seq=0)
        elif origin == "difference":
            raw = difference
        else:
            raw = types.UpdatesTooLong()

        await manager.handle_raw_update(raw)

        assert [event.raw for event in delivered] == ([recovered_message, trailing_read] if origin == "mixed" else [recovered_message])
        requests = [request for request in client.update_requests if isinstance(request, functions.UpdatesGetChannelDifference)]
        assert len(requests) == 1
        assert requests[0].channel.channel_id == 123
        assert requests[0].pts == (stored_pts or notification_pts)
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.update_state.pts == 0
        assert record.metadata["updates"]["channels"]["123"]["pts"] == 13

    run(scenario())


@pytest.mark.parametrize("channel_id", [None, 123])
@pytest.mark.parametrize(("pts", "pts_count", "applied"), [(9, 0, False), (10, 0, True), (10, 1, False), (11, 2, False), (12, 2, True)])
def test_pts_comparison_uses_count_for_stale_equal_and_next_ranges(channel_id: int | None, pts: int, pts_count: int, applied: bool) -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10) if channel_id is None else storage_with_channel_state(channel_id=channel_id, pts=10)
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        manager = client._update_manager
        delivered: list[Update] = []
        manager.on(Update, delivered.append)
        update = types.UpdateDeleteMessages(messages=(55,), pts=pts, pts_count=pts_count) if channel_id is None else types.UpdateDeleteChannelMessages(channel_id=channel_id, messages=(55,), pts=pts, pts_count=pts_count)

        await manager.handle_raw_update(update)
        await manager.handle_raw_update(update)

        assert [event.raw for event in delivered] == ([update] if applied else [])
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        expected_pts = pts if applied else 10
        if channel_id is None:
            assert record.update_state.pts == expected_pts
        else:
            assert record.metadata["updates"]["channels"][str(channel_id)]["pts"] == expected_pts
            assert record.update_state.pts == 0
        assert client.update_requests == []

    run(scenario())


@pytest.mark.parametrize(("qts", "applied"), [(7, False), (8, False), (9, True)])
def test_qts_comparison_ignores_stale_updates_and_applies_next(qts: int, applied: bool) -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10, qts=8)
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        manager = client._update_manager
        delivered: list[Update] = []
        manager.on(Update, delivered.append)
        update = types.UpdateBotDeleteBusinessMessage(connection_id="business", peer=types.PeerUser(user_id=42), messages=(7,), qts=qts)

        await manager.handle_raw_update(update)
        await manager.handle_raw_update(update)

        assert [event.raw for event in delivered] == ([update] if applied else [])
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.update_state.pts == 10
        assert record.update_state.qts == (qts if applied else 8)
        assert client.update_requests == []

    run(scenario())


@pytest.mark.parametrize("sequence", ["pts", "channel_pts", "channel_read", "qts"])
def test_unresolved_update_gap_keeps_unit_retryable(sequence: str) -> None:
    async def scenario() -> None:
        if sequence in {"channel_pts", "channel_read"}:
            storage = storage_with_channel_state(pts=10)
            behind = types.UpdatesChannelDifferenceEmpty(final=True, pts=10)
            caught_up = types.UpdatesChannelDifferenceEmpty(final=True, pts=13 if sequence == "channel_read" else 12)
            update = types.UpdateReadChannelInbox(channel_id=123, max_id=7, still_unread_count=0, pts=13) if sequence == "channel_read" else types.UpdateDeleteChannelMessages(channel_id=123, messages=(55,), pts=13, pts_count=1)
        else:
            storage = storage_with_state(pts=10, qts=8)
            behind = types.UpdatesDifference(new_messages=(), new_encrypted_messages=(), other_updates=(), chats=(), users=(), state=types.UpdatesState(pts=10, qts=8, date=100, seq=0, unread_count=0))
            caught_up = types.UpdatesDifference(new_messages=(), new_encrypted_messages=(), other_updates=(), chats=(), users=(), state=types.UpdatesState(pts=12 if sequence == "pts" else 10, qts=10 if sequence == "qts" else 8, date=101, seq=0, unread_count=0))
            update = types.UpdateDeleteMessages(messages=(55,), pts=13, pts_count=1) if sequence == "pts" else types.UpdateBotDeleteBusinessMessage(connection_id="business", peer=types.PeerUser(user_id=42), messages=(7,), qts=11)
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage), [behind, caught_up])
        manager = client._update_manager
        delivered: list[Update] = []
        manager.on(Update, delivered.append)

        await manager.handle_raw_update(update)

        assert delivered == []
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.metadata["updates"]["recent_update_keys"] == []
        if sequence in {"channel_pts", "channel_read"}:
            assert record.metadata["updates"]["channels"]["123"]["pts"] == 10
            assert record.update_state.pts == 0
        else:
            assert record.update_state.pts == 10
            assert record.update_state.qts == 8

        await manager.handle_raw_update(update)

        assert [event.raw for event in delivered] == [update]
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        if sequence in {"channel_pts", "channel_read"}:
            assert record.metadata["updates"]["channels"]["123"]["pts"] == 13
            assert record.update_state.pts == 0
        else:
            assert record.update_state.pts == (13 if sequence == "pts" else 10)
            assert record.update_state.qts == (11 if sequence == "qts" else 8)
        assert len(client.update_requests) == 2

    run(scenario())


def test_difference_updates_apply_after_messages_without_individual_pts() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10)
        read = types.UpdateReadHistoryInbox(peer=types.PeerUser(user_id=42), max_id=8, still_unread_count=0, pts=13, pts_count=1)
        difference = types.UpdatesDifference(new_messages=(raw_message(7, "first missing", date=100), raw_message(8, "second missing", date=101)), new_encrypted_messages=(), other_updates=(read,), chats=(), users=(), state=types.UpdatesState(pts=13, qts=0, date=102, seq=0, unread_count=0))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage), [difference])
        manager = client._update_manager
        delivered: list[Update] = []
        manager.on(Update, delivered.append)
        current = short_message(9, "current", pts=14, date=103)

        await manager.handle_raw_update(current)

        assert [event.raw for event in delivered] == [*difference.new_messages, read, current]
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.update_state.pts == 14
        assert len(client.update_requests) == 1

    run(scenario())
# fmt: on


def test_gap_recovery_fetches_difference_before_emitting_current_update() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10, qts=0, seq=0, date=50)
        difference = types.UpdatesDifference(
            new_messages=(raw_message(111, "missing", date=100),),
            new_encrypted_messages=(),
            other_updates=(),
            chats=(),
            users=(types.User(id=42, access_hash=9000, first_name="Alice", username="alice"),),
            state=types.UpdatesState(pts=12, qts=0, date=100, seq=0, unread_count=0),
        )
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage), [difference])
        await client.connect()
        iterator = client.iter_updates()
        await client._handle_raw_update(short_message(112, "current", pts=13, date=101))
        first = await anext(iterator)
        second = await anext(iterator)
        assert isinstance(first, NewMessage)
        assert isinstance(second, NewMessage)
        assert first.message is not None
        assert second.message is not None
        assert [first.message.text, second.message.text] == ["missing", "current"]
        assert len(client.update_requests) == 1
        request = client.update_requests[0]
        assert isinstance(request, functions.UpdatesGetDifference)
        assert request.pts == 10
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.update_state.pts == 13
        assert any(peer.id == 42 and peer.access_hash == 9000 for peer in record.peers)
        await client.disconnect()

    run(scenario())


def test_channel_gap_recovery_uses_channel_difference_and_persists_channel_cursor() -> None:
    async def scenario() -> None:
        channel_id = 123
        storage = storage_with_channel_state(channel_id=channel_id, pts=10)
        difference = types.UpdatesChannelDifference(
            final=True,
            pts=12,
            new_messages=(raw_channel_message(111, "missing", channel_id=channel_id, date=100),),
            other_updates=(),
            chats=(
                types.Channel(
                    id=channel_id, access_hash=999, title="Channel", photo=types.ChatPhotoEmpty(), date=1_700_000_000
                ),
            ),
            users=(),
        )
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage), [difference])
        await client.connect()
        iterator = client.iter_updates()
        await client._handle_raw_update(
            types.UpdateNewChannelMessage(
                message=raw_channel_message(112, "current", channel_id=channel_id, date=101), pts=13, pts_count=1
            )
        )
        first = await anext(iterator)
        second = await anext(iterator)
        assert isinstance(first, NewMessage)
        assert isinstance(second, NewMessage)
        assert first.message is not None
        assert second.message is not None
        assert [first.message.text, second.message.text] == ["missing", "current"]
        assert len(client.update_requests) == 1
        request = client.update_requests[0]
        assert isinstance(request, functions.UpdatesGetChannelDifference)
        assert isinstance(request.channel, types.InputChannel)
        assert request.channel.channel_id == channel_id
        assert request.channel.access_hash == 999
        assert isinstance(request.filter, types.ChannelMessagesFilterEmpty)
        assert request.pts == 10
        loaded = await storage.load()
        assert loaded is not None
        channels = loaded["metadata"]["updates"]["channels"]
        assert channels[str(channel_id)]["pts"] == 13
        await client.disconnect()

    run(scenario())


def test_channel_difference_too_long_persists_dialog_pts_between_rounds() -> None:
    async def scenario() -> None:
        channel_id = 123
        storage = storage_with_channel_state(channel_id=channel_id, pts=10)
        responses: list[object] = [
            types.UpdatesChannelDifferenceTooLong(
                final=False, dialog=SimpleNamespace(pts=40), messages=(), chats=(), users=()
            ),
            types.UpdatesChannelDifferenceEmpty(final=True, pts=41),
        ]
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage), responses)
        await client.connect()

        await client._update_manager._recover_channel_gap(channel_id)

        requests = [
            request for request in client.update_requests if isinstance(request, functions.UpdatesGetChannelDifference)
        ]
        assert [request.pts for request in requests] == [10, 40]
        assert client._update_manager._current_cursor().channel_cursor(channel_id).pts == 41
        await client.disconnect()

    run(scenario())


def test_channel_gap_without_access_hash_does_not_apply_or_advance_gapped_update() -> None:
    async def scenario() -> None:
        channel_id = 123
        storage = InMemorySessionStorage(SessionRecord(metadata={"updates": {"channels": {"123": {"pts": 10}}}}))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        await client.connect()

        events = await client._update_manager._process_raw_update(
            types.UpdateNewChannelMessage(
                message=raw_channel_message(112, "current", channel_id=channel_id, date=101), pts=13, pts_count=1
            )
        )

        assert events == []
        assert client._update_manager._current_cursor().channel_cursor(channel_id).pts == 10
        assert client.update_requests == []
        await client.disconnect()

    run(scenario())


def test_qts_gap_triggers_global_difference_recovery() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10, qts=3, date=50)
        difference = types.UpdatesDifference(
            new_messages=(),
            new_encrypted_messages=(),
            other_updates=(),
            chats=(),
            users=(),
            state=types.UpdatesState(pts=10, qts=5, date=100, seq=0, unread_count=0),
        )
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage), [difference])
        await client.connect()

        await client._update_manager.handle_raw_update(SimpleNamespace(qts=6))

        assert isinstance(client.update_requests[0], functions.UpdatesGetDifference)
        assert client.update_requests[0].qts == 3
        assert client._update_manager._current_cursor().qts == 6
        await client.disconnect()

    run(scenario())


def test_identityless_updates_are_not_collapsed_by_type_name() -> None:
    async def scenario() -> None:
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage_with_state()))
        await client.connect()

        first = await client._update_manager._process_raw_update(SimpleNamespace(value="first"))
        second = await client._update_manager._process_raw_update(SimpleNamespace(value="second"))

        assert len(first) == 1
        assert len(second) == 1
        await client.disconnect()

    run(scenario())


def test_first_channel_messages_seed_independent_cursor_and_deduplicate_difference() -> None:
    async def scenario() -> None:
        client = FakeUpdateClient(
            ClientConfig(api_id=1, api_hash="offline", session_storage=storage_with_state(pts=10))
        )
        manager = client._update_manager
        delivered: list[NewMessage] = []
        manager.on(NewMessage, delivered.append)
        entity = types.MessageEntityBold(offset=0, length=1)
        message = types.Message(
            id=1,
            peer_id=types.PeerChannel(channel_id=777),
            date=100,
            message="a",
            entities=(entity,),
            media=types.MessageMediaEmpty(),
        )
        await manager.handle_raw_update(types.UpdateNewChannelMessage(message=message, pts=50, pts_count=1))
        await manager.handle_raw_update(
            types.UpdateNewChannelMessage(message=raw_channel_message(2, "b", channel_id=777), pts=51, pts_count=1)
        )
        state = types.UpdatesState(pts=10, qts=0, seq=0, date=100, unread_count=0)
        await manager.handle_raw_update(
            types.UpdatesDifference(
                new_messages=(message,), new_encrypted_messages=(), other_updates=(), users=(), chats=(), state=state
            )
        )
        assert [event.message.text for event in delivered if event.message] == ["a", "b"]
        assert delivered[0].message is not None
        assert delivered[0].message.media is None and delivered[0].message.entities == (entity,)
        assert manager._current_cursor().channel_cursor(777).pts == 51
        assert client.update_requests == []

    run(scenario())


def test_failed_cursor_commit_can_retry_the_same_message() -> None:
    class FailingStorage(InMemorySessionStorage):
        fail = True

        async def mutate(self, transform):
            if self.fail:
                self.fail = False
                raise OSError("storage temporarily unavailable")
            return await super().mutate(transform)

    async def scenario() -> None:
        storage = FailingStorage(SessionRecord(update_state=UpdateState(pts=10)))
        manager = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))._update_manager
        delivered: list[Update] = []
        manager.on(Update, delivered.append)
        raw = short_message(21, "hello", pts=11)
        with pytest.raises(OSError):
            await manager.handle_raw_update(raw)
        assert manager._current_cursor().pts == 10 and not delivered
        await manager.handle_raw_update(raw)
        assert [event.raw for event in delivered] == [raw]

    run(scenario())


def test_too_old_difference_refreshes_all_counters_and_fetches_again() -> None:
    async def scenario() -> None:
        state = types.UpdatesState(pts=400, qts=9, seq=8, date=100, unread_count=0)
        encrypted = tuple(
            types.EncryptedMessageService(random_id=i, chat_id=70, date=100, bytes=b"test") for i in (1, 2)
        )
        diff = types.UpdatesDifference(
            new_messages=(), new_encrypted_messages=encrypted, other_updates=(), chats=(), users=(), state=state
        )
        client = FakeUpdateClient(
            ClientConfig(api_id=1, api_hash="offline", session_storage=storage_with_state(pts=1)),
            [types.UpdatesDifferenceTooLong(pts=350), state, diff],
        )
        delivered: list[Update] = []
        client.on(Update, delivered.append)
        await client._handle_raw_update(types.UpdatesTooLong())
        first, refresh, final = client.update_requests
        assert isinstance(first, functions.UpdatesGetDifference) and first.pts == 1
        assert isinstance(refresh, functions.UpdatesGetState)
        assert isinstance(final, functions.UpdatesGetDifference) and (final.pts, final.qts, final.date) == (400, 9, 100)
        assert [event.raw for event in delivered] == list(encrypted)

    run(scenario())


def test_startup_fetches_offline_message_without_an_application_rpc() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                auth_key=AuthKey(dc_id=2, key=AUTH_KEY), user=UserIdentity(id=100), update_state=UpdateState(pts=8)
            )
        )
        message = raw_message(8, "offline")
        state = types.UpdatesState(pts=9, qts=0, date=100, seq=2, unread_count=0)
        response = types.UpdatesDifference(
            new_messages=(message,), new_encrypted_messages=(), other_updates=(), users=(), chats=(), state=state
        )
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [response])
        async with client:
            iterator = client.iter_updates()
            event = await asyncio.wait_for(anext(iterator), timeout=1)
            assert isinstance(event, NewMessage) and event.message and event.message.raw == message
            assert len(client.update_requests) == 1
            request = client.update_requests[0]
            assert isinstance(request, functions.UpdatesGetDifference) and request.pts == 8
            await iterator.aclose()

    run(scenario())


def test_startup_retries_temporary_difference_failure_without_new_traffic(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("miniproto.updates.manager._INITIAL_RECOVERY_RETRY_DELAY", 0.001)

    async def scenario() -> None:
        storage = InMemorySessionStorage(
            SessionRecord(
                auth_key=AuthKey(dc_id=2, key=AUTH_KEY), user=UserIdentity(id=100), update_state=UpdateState(pts=8)
            )
        )
        message = raw_message(23, "after reconnect")
        response = types.UpdatesDifference(
            new_messages=(message,),
            new_encrypted_messages=(),
            other_updates=(),
            chats=(),
            users=(),
            state=types.UpdatesState(pts=9, qts=0, date=100, seq=2, unread_count=0),
        )
        client = FakeUpdateClient(
            ClientConfig(api_id=1, api_hash="offline", session_storage=storage),
            [ConnectionError("offline"), ConnectionError("offline"), response],
        )
        async with client:
            event = await asyncio.wait_for(anext(client.iter_updates()), timeout=1)
            assert isinstance(event, NewMessage) and event.message and event.message.id == 23
            assert len(client.update_requests) == 3
            assert all(
                isinstance(req, functions.UpdatesGetDifference) and req.pts == 8 for req in client.update_requests
            )

    run(scenario())


@pytest.mark.parametrize("policy", ["drop_oldest", "drop_newest"])
def test_raw_queue_overflow_coalesces_recovery_before_next_batch(policy: UpdateQueueOverflowPolicy) -> None:
    async def scenario() -> None:
        difference = types.UpdatesDifference(
            new_messages=(raw_message(18, "recovered"),),
            new_encrypted_messages=(),
            other_updates=(),
            chats=(),
            users=(),
            state=types.UpdatesState(pts=11, qts=5, seq=4, date=60, unread_count=0),
        )
        client = FakeUpdateClient(
            ClientConfig(
                api_id=1,
                api_hash="hash",
                session_storage=storage_with_state(pts=10, qts=4),
                update_queue_size=1,
                update_queue_overflow=policy,
            ),
            [difference],
        )
        async with client:
            for i in range(4):
                await client._feed_raw_update(types.Updates(updates=(), chats=(), users=(), seq=i + 1, date=60))
            event = await asyncio.wait_for(anext(client.iter_updates()), 2)
            assert isinstance(event, NewMessage) and event.message and event.message.id == 18
            assert len(client.update_requests) == 1
            request = client.update_requests[0]
            assert isinstance(request, functions.UpdatesGetDifference) and request.pts == 10 and request.qts == 4

    run(scenario())


def test_idle_updates_recover_without_a_new_packet_and_stop_on_disconnect(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("miniproto.updates.manager._UPDATE_SILENCE_SECONDS", 0.05)

    async def scenario() -> None:
        difference = types.UpdatesDifference(
            new_messages=(raw_message(23, "idle"),),
            new_encrypted_messages=(),
            other_updates=(),
            chats=(),
            users=(),
            state=types.UpdatesState(pts=9, qts=2, date=100, seq=1, unread_count=0),
        )
        client = FakeUpdateClient(
            ClientConfig(api_id=1, api_hash="hash", session_storage=storage_with_state(pts=8, qts=2)), [difference]
        )
        async with client:
            event = await asyncio.wait_for(anext(client.iter_updates()), 2)
            assert isinstance(event, NewMessage) and event.message and event.message.id == 23
        await asyncio.sleep(0.08)
        assert len(client.update_requests) == 1
        request = client.update_requests[0]
        assert isinstance(request, functions.UpdatesGetDifference) and request.pts == 8 and request.qts == 2
        assert client._update_manager._silence_timer is None

    run(scenario())


def test_background_burst_commits_once_before_handlers_and_waits_for_iterator_space() -> None:
    class CountingStorage(InMemorySessionStorage):
        commits = 0

        async def mutate(self, transform):
            self.commits += 1
            return await super().mutate(transform)

    async def scenario() -> None:
        storage = CountingStorage()
        client = FakeUpdateClient(
            ClientConfig(
                api_id=1, api_hash="offline", session_storage=storage, update_queue_size=3, update_queue_overflow="wait"
            )
        )
        async with client:
            for number in range(1, 4):
                await client._feed_raw_update(_queued_raw_message(number))
            iterator = client.iter_updates()
            first = await asyncio.wait_for(anext(iterator), timeout=1)
            assert isinstance(first, NewMessage) and first.message and first.message.id == 1
            assert session_record_from_mapping(await storage.load() or {}).update_state.pts == 3
            assert storage.commits == 1
            await client._handle_raw_update(_queued_raw_message(4))
            waiting = asyncio.create_task(client._handle_raw_update(_queued_raw_message(5)))
            await asyncio.sleep(0)
            assert not waiting.done()
            second = await anext(iterator)
            assert isinstance(second, NewMessage) and second.message and second.message.id == 2
            await asyncio.wait_for(waiting, timeout=1)
            await iterator.aclose()

    run(scenario())


def test_default_background_handler_failure_and_absent_iterator_allow_progress() -> None:
    async def scenario() -> None:
        client = FakeUpdateClient(
            ClientConfig(api_id=1, api_hash="offline", update_queue_size=1, session_storage=InMemorySessionStorage())
        )
        arrived = asyncio.Event()
        seen: list[int] = []
        await client.connect()
        await client._handle_raw_update(_queued_raw_message(1))
        await client._handle_raw_update(_queued_raw_message(2))
        iterator = client.iter_updates()
        newest = await anext(iterator)
        assert isinstance(newest, NewMessage) and newest.message and newest.message.id == 2
        await iterator.aclose()

        @client.on(NewMessage)
        def sometimes_fails(event: NewMessage) -> None:
            assert event.message
            if event.message.id == 3:
                raise ValueError("handler failure")

        @client.on(NewMessage)
        def record(event: NewMessage) -> None:
            assert event.message
            seen.append(event.message.id)
            arrived.set()

        for i in (3, 4):
            arrived.clear()
            await client._feed_raw_update(_queued_raw_message(i))
            await asyncio.wait_for(arrived.wait(), timeout=1)
        assert seen == [3, 4]
        await client.disconnect()

    run(scenario())


def test_wait_policy_handler_can_await_child_rpc_while_raw_queue_is_full() -> None:
    async def scenario() -> None:
        client = FakeUpdateClient(
            ClientConfig(
                api_id=1,
                api_hash="offline",
                session_storage=InMemorySessionStorage(),
                update_queue_size=1,
                update_queue_overflow="wait",
            )
        )
        delivered = asyncio.Event()
        observed: list[object] = []
        first = _queued_raw_message(1)
        second = _queued_raw_message(2)
        notification = types.UpdateConfig()

        @client.on(Update)
        async def handle(event: Update) -> None:
            observed.append(event.raw)
            if event.raw is first:
                await client._feed_raw_update(second)
                await asyncio.gather(
                    client._update_manager._feed_rpc_result(object(), types.UpdateShort(update=notification, date=100))
                )
            if len(observed) == 3:
                delivered.set()

        async with client:
            await client._feed_raw_update(first)
            await asyncio.wait_for(delivered.wait(), timeout=1)
        assert observed == [first, notification, second]

    run(scenario())


def test_flat_legacy_session_keeps_its_key_while_persisting_updates() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage({"dc_id": 2, "auth_key": AUTH_KEY})
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
        async with client:
            await client._handle_raw_update(_queued_raw_message(1))
            record = session_record_from_mapping(await storage.load() or {})
            assert record.auth_key is not None and record.auth_key.key == AUTH_KEY
            assert record.update_state.pts == 1
        assert client.update_requests == []

    run(scenario())


@pytest.mark.parametrize("child_task", [False, True])
def test_handler_can_disconnect_and_release_its_drainer(child_task: bool) -> None:
    async def scenario() -> None:
        client = client_with_queue(policy="drop_oldest")

        @client.on(NewMessage)
        async def close(_: NewMessage) -> None:
            if child_task:
                await asyncio.gather(client.disconnect())
            else:
                await client.disconnect()

        await client.connect()
        drainer = client._update_manager._task
        assert drainer is not None
        await client._feed_raw_update(_queued_raw_message(1))
        await asyncio.wait_for(asyncio.shield(drainer), timeout=1)
        assert not client.is_connected

    run(scenario())


# fmt: off
def test_layer230_identityless_wallet_updates_preserve_distinct_raw_states() -> None:
    async def scenario() -> None:
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage_with_state()))
        first_raw = types.UpdateWalletState.deserialize(bytes.fromhex("aaf2c36a ecb2b99c 01000000"))
        second_raw = types.UpdateWalletState.deserialize(bytes.fromhex("aaf2c36a 6b34c595 05000000 03616263 02102000 0807060504030201"))
        await client.connect()
        try:
            first = await client._update_manager._process_raw_update(first_raw)
            second = await client._update_manager._process_raw_update(second_raw)
            assert [type(event) for event in first + second] == [Update, Update]
            assert first[0].raw is first_raw
            assert second[0].raw is second_raw
            assert first_raw.state == types.WalletStateEmpty(creating=True)
            assert second_raw.state == types.WalletState(backup_enabled=True, can_enable_backup=True, address="abc", public_key=b"\x10\x20", balance=0x0102030405060708)
        finally:
            await client.disconnect()

    run(scenario())
# fmt: on


def test_zero_global_cursors_detect_missing_initial_ranges() -> None:
    async def scenario() -> None:
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage_with_state()))
        await client.connect()
        manager = client._update_manager

        assert manager._pts_gap(short_message(100, "late", pts=2, date=100))
        assert manager._qts_gap(SimpleNamespace(qts=2))
        assert manager._sequence_gap(SimpleNamespace(seq=2, seq_start=2))

        await client.disconnect()

    run(scenario())


def test_updates_container_advances_pts_without_false_gap_recovery() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10)
        container = types.Updates(
            updates=(
                types.UpdateNewMessage(message=raw_message(501, "first", date=501), pts=11, pts_count=1),
                types.UpdateNewMessage(message=raw_message(502, "second", date=502), pts=12, pts_count=1),
            ),
            users=(),
            chats=(),
            date=502,
            seq=1,
        )
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        await client.connect()
        iterator = client.iter_updates()
        await client._handle_raw_update(container)
        first = await anext(iterator)
        second = await anext(iterator)
        assert isinstance(first, NewMessage)
        assert isinstance(second, NewMessage)
        assert first.message is not None
        assert second.message is not None
        assert [first.message.text, second.message.text] == ["first", "second"]
        assert client.update_requests == []
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.update_state.pts == 12
        assert record.update_state.seq == 1
        await client.disconnect()

    run(scenario())


def test_update_short_wrapper_normalizes_inner_update() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10)
        raw_update = types.UpdateShort(
            update=types.UpdateNewMessage(message=raw_message(201, "wrapped", date=201), pts=11, pts_count=1), date=201
        )
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        await client.connect()
        await client._handle_raw_update(raw_update)
        event = await anext(client.iter_updates())
        assert isinstance(event, NewMessage)
        assert event.message is not None
        assert event.message.text == "wrapped"
        await client.disconnect()

    run(scenario())


def test_pushed_updates_from_real_sender_reach_iter_updates() -> None:
    async def scenario() -> None:
        pushed = types.UpdateShortMessage(id=901, user_id=42, message="pushed", pts=11, pts_count=1, date=901)

        def handle(message):
            if message.seq_no % 2 == 0:
                return None
            query, _ = decode_object(message.body)
            if isinstance(_innermost_request(query), functions.UpdatesGetDifference):
                return RpcResult(req_msg_id=message.msg_id, result=types.UpdatesDifferenceEmpty(date=101, seq=0))
            return MessageContainer(
                messages=(
                    MessageContainerItem(msg_id=message.msg_id + 1, seq_no=1, body=pushed.serialize()),
                    MessageContainerItem(
                        msg_id=message.msg_id + 5,
                        seq_no=3,
                        body=RpcResult(
                            req_msg_id=message.msg_id,
                            result=types.NearestDc(country="US", this_dc=2, nearest_dc=2).serialize(),
                        ),
                    ),
                )
            )

        transport = TransportConfig(mode="tcp_intermediate", read_timeout=2.0)
        async with FakeMTProtoServer(AUTH_KEY, transport, handle) as server:
            endpoint = server.endpoint
            storage = InMemorySessionStorage(
                SessionRecord(
                    dc_id=2,
                    auth_key=AuthKey(dc_id=2, key=AUTH_KEY, key_id=123),
                    user=UserIdentity(id=100),
                    peers=(PeerCacheEntry(kind="user", id=42, access_hash=900),),
                    dc_options=(DCOption(id=2, ip_address=endpoint.host, port=endpoint.port),),
                    update_state=UpdateState(pts=10, qts=0, seq=0, date=datetime.fromtimestamp(1, UTC)),
                )
            )
            client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage, transport=transport))
            await client.connect()
            await client.invoke(functions.HelpGetNearestDc())
            event = await asyncio.wait_for(anext(client.iter_updates()), timeout=2.0)
            assert isinstance(event, NewMessage)
            assert event.message is not None
            assert event.message.text == "pushed"
            await client.disconnect()

    run(scenario())


def test_update_queue_drop_oldest_overflow_policy_keeps_latest_update() -> None:
    async def scenario() -> None:
        client = Client(
            ClientConfig(
                api_id=1,
                api_hash="hash",
                session_storage=InMemorySessionStorage(),
                update_queue_size=1,
                update_queue_overflow="drop_oldest",
            )
        )
        await client._emit_new_message(public_message("old", message_id=1))
        await client._emit_new_message(public_message("new", message_id=2))
        event = await anext(client.iter_updates())
        assert isinstance(event, NewMessage)
        assert event.message is not None
        assert event.message.text == "new"

    run(scenario())


def test_update_queue_drop_newest_overflow_policy_keeps_existing_update() -> None:
    async def scenario() -> None:
        seen: list[str] = []
        client = Client(
            ClientConfig(
                api_id=1,
                api_hash="hash",
                session_storage=InMemorySessionStorage(),
                update_queue_size=1,
                update_queue_overflow="drop_newest",
            )
        )

        @client.on(NewMessage)
        def handle(event: NewMessage) -> None:
            if event.message is not None:
                seen.append(event.message.text)

        iterator = client.iter_updates()
        pending = asyncio.create_task(anext(iterator))
        await asyncio.sleep(0)
        await client._emit_new_message(public_message("old", message_id=1))
        await client._emit_new_message(public_message("new", message_id=2))
        event = await pending
        assert isinstance(event, NewMessage)
        assert event.message is not None
        assert event.message.text == "old"
        assert seen == ["old"]
        await iterator.aclose()

    run(scenario())


def test_reconnect_reuses_persisted_duplicate_window() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10)
        first_client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        raw_update = short_message(301, "persisted", pts=11, date=301)
        await first_client.connect()
        await first_client._handle_raw_update(raw_update)
        event = await anext(first_client.iter_updates())
        assert isinstance(event, NewMessage)
        persisted = await storage.load()
        assert persisted is not None
        await first_client.disconnect()
        reopened = InMemorySessionStorage(persisted)
        second_client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=reopened))
        await second_client.connect()
        iterator = second_client.iter_updates()
        await second_client._handle_raw_update(raw_update)
        with pytest.raises(TimeoutError):
            await asyncio.wait_for(anext(iterator), timeout=0.01)
        await second_client.disconnect()

    run(scenario())


def test_background_update_task_surfaces_handler_exceptions_on_disconnect() -> None:
    async def scenario() -> None:
        client = FakeUpdateClient(
            ClientConfig(
                api_id=1, api_hash="hash", session_storage=InMemorySessionStorage(), update_queue_overflow="raise"
            )
        )

        @client.on(NewMessage)
        def fail(_: NewMessage) -> None:
            raise RuntimeError("handler exploded")

        await client.connect()
        await client._feed_raw_update(short_message(401, "boom", pts=1, date=401))
        await asyncio.sleep(0.05)
        with pytest.raises(RuntimeError, match="handler exploded"):
            await client.disconnect()

    run(scenario())


def test_update_config_validates_overflow_policy_and_duplicate_window() -> None:
    invalid_policy: Any = "invalid"
    with pytest.raises(ValueError, match="update_queue_overflow"):
        ClientConfig(api_id=1, api_hash="hash", update_queue_overflow=invalid_policy)
    with pytest.raises(ValueError, match="update_duplicate_window"):
        ClientConfig(api_id=1, api_hash="hash", update_duplicate_window=0)


def test_min_update_entity_cannot_poison_full_cached_access_hash() -> None:
    full = PeerCacheEntry(
        id=123, kind="channel", access_hash=999, username="full-channel", raw={"title": "Full channel"}
    )
    partial = EntityReference(id=123, kind="channel", updated_at=datetime.now(UTC))
    assert merge_peer_cache_entries((full,), (partial,)) == (
        PeerCacheEntry(
            id=123,
            kind="channel",
            access_hash=999,
            username="full-channel",
            updated_at=partial.updated_at,
            raw={"title": "Full channel"},
            username_observed_at=full.username_observed_at,
        ),
    )


def test_min_update_preserves_live_cursor_channel_access_hash() -> None:
    full = EntityReference(id=123, kind="channel", access_hash=999, username="full-channel", title="Full channel")
    partial = EntityReference(id=123, kind="channel", updated_at=datetime.now(UTC))
    cursor = UpdateCursor(entities=(full,)).with_entities((partial,))
    assert cursor.entities == (
        EntityReference(
            id=123,
            kind="channel",
            access_hash=999,
            username="full-channel",
            title="Full channel",
            updated_at=partial.updated_at,
            username_observed_at={"full-channel": full.updated_at},
        ),
    )


def test_update_delivered_entity_invalidates_warm_peer_index_once() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(peers=(PeerCacheEntry(id=1, kind="user", access_hash=11),)))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        assert await client.resolve_peer(1) == Peer(id=1, kind="user", access_hash=11)
        warm = client._peer_cache.index_stats
        await client._update_manager.handle_raw_update(
            types.Updates(
                updates=(), users=(types.User(id=2, access_hash=22, username="delivered"),), chats=(), date=100, seq=0
            )
        )
        assert await client.resolve_peer("@delivered") == Peer(id=2, kind="user", access_hash=22)
        assert client._peer_cache.index_stats["rebuilds"] == warm["rebuilds"] + 1
        after = client._peer_cache.index_stats
        assert await client.resolve_peer(2) == Peer(id=2, kind="user", access_hash=22)
        assert client._peer_cache.index_stats == after

    run(scenario())


def client_with_queue(size: int = 1000, policy: UpdateQueueOverflowPolicy = "raise") -> Client:
    return Client(ClientConfig(api_id=1, api_hash="synthetic-update-queue", session_storage=InMemorySessionStorage(), update_queue_size=size, update_queue_overflow=policy))  # fmt: skip


def _queued_message(number: int) -> NewMessage:
    date = datetime.fromtimestamp(100, UTC)
    return NewMessage(date=date, message=Message(id=number, peer=Peer(id=42, kind="user"), text=str(number), date=date))


def _queued_raw_message(number: int) -> types.UpdateShortMessage:
    return types.UpdateShortMessage(id=number, user_id=42, message=str(number), pts=number, pts_count=1, date=100 + number)  # fmt: skip


@pytest.mark.parametrize(("policy", "size"), [("raise", 2), ("drop_newest", 2), ("drop_oldest", 2)])
def test_callback_only_delivery_exceeds_queue_capacity(policy: UpdateQueueOverflowPolicy, size: int) -> None:
    async def scenario() -> None:
        client = client_with_queue(size=size, policy=policy)
        seen: list[int] = []
        delivered = asyncio.Event()

        @client.on(NewMessage)
        def receive(update: NewMessage) -> None:
            assert update.message is not None
            seen.append(update.message.id)
            delivered.set()

        await client.connect()
        waiter = asyncio.create_task(client.wait_for_updates())
        try:
            for number in range(1, client.config.update_queue_size + 8):
                delivered.clear()
                await client._feed_raw_update(_queued_raw_message(number))
                await asyncio.wait_for(delivered.wait(), timeout=1)
                await client._emit_update(Update(raw=number))
            assert seen == list(range(1, size + 8))
            assert client._update_manager._updates.empty()
            assert not waiter.done()
            stored = await client._storage.load()
            assert session_record_from_mapping(stored or {}).update_state.pts == size + 7
        finally:
            await client.disconnect()
            await waiter

    event_loop.run(scenario())


@pytest.mark.parametrize("callbacks", [False, True])
@pytest.mark.parametrize("policy", ["raise", "drop_newest", "drop_oldest"])
def test_active_iterator_preserves_overflow(callbacks: bool, policy: UpdateQueueOverflowPolicy) -> None:
    async def scenario() -> None:
        client = client_with_queue(size=2, policy=policy)
        seen: list[int] = []

        if callbacks:

            @client.on(NewMessage)
            def receive(update: NewMessage) -> None:
                assert update.message is not None
                seen.append(update.message.id)

        iterator = client.iter_updates()
        first = asyncio.create_task(anext(iterator))
        await asyncio.sleep(0)
        await client._emit_update(_queued_message(7))
        assert await first == _queued_message(7)
        await client._emit_update(_queued_message(31))
        await client._emit_update(_queued_message(12))
        if policy == "raise":
            with pytest.raises(asyncio.QueueFull):
                await client._emit_update(_queued_message(99))
        else:
            await client._emit_update(_queued_message(99))
        expected = [12, 99] if policy == "drop_oldest" else [31, 12]
        received = [await anext(iterator), await anext(iterator)]
        assert [event.message.id for event in received if isinstance(event, NewMessage) and event.message] == expected
        expected_callbacks = [7, 31, 12, 99] if policy == "drop_oldest" else [7, 31, 12]
        assert seen == (expected_callbacks if callbacks else [])
        await iterator.aclose()

    event_loop.run(scenario())


def test_callback_awaiting_iterator_observes_queue_admission_first() -> None:
    async def scenario() -> None:
        client = client_with_queue(size=1)
        consumed = asyncio.Event()
        order: list[str] = []

        @client.on(NewMessage)
        async def receive(_: NewMessage) -> None:
            await asyncio.wait_for(consumed.wait(), timeout=1)
            order.append("callback")

        iterator = client.iter_updates()

        async def consume() -> None:
            assert await anext(iterator) == _queued_message(23)
            order.append("iterator")
            consumed.set()

        consumer = asyncio.create_task(consume())
        await asyncio.sleep(0)
        await client._emit_update(_queued_message(23))
        await consumer
        assert order == ["iterator", "callback"]
        await iterator.aclose()

    event_loop.run(scenario())


@pytest.mark.parametrize("cancel", [False, True], ids=["close", "cancel"])
def test_last_iterator_releases_callback_only_delivery_without_retaining_new_copies(cancel: bool) -> None:
    async def scenario() -> None:
        client = client_with_queue(size=1)
        seen: list[NewMessage] = []
        client.on(NewMessage, seen.append)
        iterator = client.iter_updates()
        pending = asyncio.create_task(anext(iterator))
        await asyncio.sleep(0)
        if cancel:
            pending.cancel()
            with pytest.raises(asyncio.CancelledError):
                await pending
        else:
            await client._emit_update(_queued_message(4))
            assert await pending == _queued_message(4)
            await iterator.aclose()
        for number in [17, 6, 29]:
            await client._emit_update(_queued_message(number))
        assert seen == [_queued_message(number) for number in ([17, 6, 29] if cancel else [4, 17, 6, 29])]
        assert client._update_manager._updates.empty()

    event_loop.run(scenario())


def test_competing_iterators_keep_queue_owned_until_last_closes() -> None:
    async def scenario() -> None:
        client = client_with_queue(size=1)
        seen: list[NewMessage] = []
        client.on(NewMessage, seen.append)
        first = client.iter_updates()
        second = client.iter_updates()
        pending_first = asyncio.create_task(anext(first))
        pending_second = asyncio.create_task(anext(second))
        await asyncio.sleep(0)
        await client._emit_update(_queued_message(8))
        assert await pending_first == _queued_message(8)
        await first.aclose()
        await client._emit_update(_queued_message(3))
        assert await pending_second == _queued_message(3)
        await client._emit_update(_queued_message(19))
        with pytest.raises(asyncio.QueueFull):
            await client._emit_update(_queued_message(27))
        assert await anext(second) == _queued_message(19)
        await second.aclose()
        await client._emit_update(_queued_message(41))
        await client._emit_update(_queued_message(56))
        assert seen == [_queued_message(number) for number in [8, 3, 19, 41, 56]]
        assert client._update_manager._updates.empty()

    event_loop.run(scenario())


def test_callback_history_is_not_replayed_and_empty_handler_lists_keep_iterator_buffering() -> None:
    async def scenario() -> None:
        client = client_with_queue(size=1)
        client.on(NewMessage, lambda _: None)
        unopened = client.iter_updates()
        await client._emit_update(_queued_message(14))
        await client._emit_update(_queued_message(9))
        pending = asyncio.create_task(anext(unopened))
        await asyncio.sleep(0)
        assert not pending.done()
        await client._emit_update(_queued_message(22))
        assert await pending == _queued_message(22)
        await unopened.aclose()
        client._update_manager.handlers[NewMessage].clear()
        await client._emit_update(_queued_message(64))
        iterator = client.iter_updates()
        assert await anext(iterator) == _queued_message(64)
        await iterator.aclose()

    event_loop.run(scenario())


def test_background_iterator_failure_is_public_and_cursor_commits_before_delivery() -> None:
    async def scenario() -> None:
        client = client_with_queue(size=1)
        await client._handle_raw_update(_queued_raw_message(1))
        await client.connect()
        waiter = asyncio.create_task(client.wait_for_updates())
        await client._feed_raw_update(_queued_raw_message(2))
        with pytest.raises(asyncio.QueueFull):
            await asyncio.wait_for(waiter, timeout=1)
        assert client.is_connected
        stored = await client._storage.load()
        assert session_record_from_mapping(stored or {}).update_state.pts == 2
        with pytest.raises(asyncio.QueueFull):
            await client._feed_raw_update(_queued_raw_message(3))
        assert client._update_manager._raw_updates.empty()
        iterator = client.iter_updates()
        first = await anext(iterator)
        assert isinstance(first, NewMessage) and first.message is not None and first.message.id == 1
        await client.connect()
        recovered_waiter = asyncio.create_task(client.wait_for_updates())
        await client._handle_raw_update(_queued_raw_message(2))
        assert client._update_manager._updates.empty()
        await client._feed_raw_update(_queued_raw_message(3))
        recovered = await asyncio.wait_for(anext(iterator), timeout=1)
        assert isinstance(recovered, NewMessage) and recovered.message is not None and recovered.message.id == 3
        await iterator.aclose()
        await client.disconnect()
        await recovered_waiter

    event_loop.run(scenario())


def test_handler_failure_reaches_public_waiter_and_subsequent_raw_intake() -> None:
    async def scenario() -> None:
        client = client_with_queue()

        @client.on(NewMessage)
        def fail(_: NewMessage) -> None:
            raise RuntimeError("synthetic handler failure")

        await client.connect()
        waiter = asyncio.create_task(client.wait_for_updates())
        await client._feed_raw_update(_queued_raw_message(1))
        with pytest.raises(RuntimeError, match="synthetic handler failure"):
            await asyncio.wait_for(waiter, timeout=1)
        with pytest.raises(RuntimeError, match="synthetic handler failure"):
            await client._feed_raw_update(_queued_raw_message(2))
        assert client._update_manager._raw_updates.empty()
        assert client._update_manager._updates.empty()
        with pytest.raises(RuntimeError, match="synthetic handler failure"):
            await client.disconnect()

    event_loop.run(scenario())


def test_waiter_cancellation_leaves_drainer_running_and_disconnect_completes_new_waiter() -> None:
    async def scenario() -> None:
        client = client_with_queue(size=1)
        delivered = asyncio.Event()
        client.on(NewMessage, lambda _: delivered.set())
        with pytest.raises(RuntimeError, match="not running"):
            await client.wait_for_updates()
        await client.connect()
        cancelled_waiter = asyncio.create_task(client.wait_for_updates())
        await asyncio.sleep(0)
        cancelled_waiter.cancel()
        with pytest.raises(asyncio.CancelledError):
            await cancelled_waiter
        await client._feed_raw_update(_queued_raw_message(1))
        await asyncio.wait_for(delivered.wait(), timeout=1)
        waiter = asyncio.create_task(client.wait_for_updates())
        await asyncio.sleep(0)
        await client.disconnect()
        await asyncio.wait_for(waiter, timeout=1)

    event_loop.run(scenario())


def test_slow_callback_still_exposes_real_raw_queue_backpressure() -> None:
    async def scenario() -> None:
        client = client_with_queue(size=1)
        started = asyncio.Event()
        release = asyncio.Event()
        finished = asyncio.Event()
        seen: list[int] = []

        @client.on(NewMessage)
        async def receive(update: NewMessage) -> None:
            assert update.message is not None
            seen.append(update.message.id)
            if update.message.id == 1:
                started.set()
                await release.wait()
            else:
                finished.set()

        await client.connect()
        await client._feed_raw_update(_queued_raw_message(1))
        await asyncio.wait_for(started.wait(), timeout=1)
        await client._feed_raw_update(_queued_raw_message(2))
        with pytest.raises(asyncio.QueueFull):
            await client._feed_raw_update(_queued_raw_message(3))
        release.set()
        await asyncio.wait_for(finished.wait(), timeout=1)
        assert seen == [1, 2]
        assert client._update_manager._updates.empty()
        await client.disconnect()

    event_loop.run(scenario())


UPDATE_ALIAS_STORAGE_KEY = b"offline-update-alias-fixture-key"


UPDATE_OLD_PHONE = "+15550103300"


# fmt: off
def raw_entity(kind: Literal["user", "self", "channel"], *, replacement: bool, minimal: bool = False) -> types.User | types.Channel:
    usernames = (
        types.Username(username="oldsecondary", active=False),
        types.Username(username="newsecondary", active=True),
        types.Username(username="othersecondary", active=True),
        types.Username(username="inactive", active=False),
    ) if replacement else None
    username = "newprimary" if replacement else None
    if kind in {"user", "self"}:
        return types.User(id=71, self_=kind == "self", access_hash=999 if minimal else 717, first_name="Observed", username=username, usernames=usernames, min=minimal)
    return types.Channel(id=71, access_hash=999 if minimal else 717, title="Observed channel", photo=types.ChatPhotoEmpty(), date=100, username=username, usernames=usernames, min=minimal)


def container(entity: types.User | types.Channel, source: str) -> object:
    users = (entity,) if isinstance(entity, types.User) else ()
    chats = (entity,) if isinstance(entity, types.Channel) else ()
    if source == "difference":
        return types.UpdatesDifference(new_messages=(), new_encrypted_messages=(), other_updates=(), users=users, chats=chats, state=types.UpdatesState(pts=0, qts=0, date=100, seq=0, unread_count=0))
    return types.Updates(updates=(), users=users, chats=chats, date=100, seq=0)


@pytest.mark.parametrize("kind", ["user", "self", "channel"])
@pytest.mark.parametrize("source", ["push", "difference"])
@pytest.mark.parametrize("replacement", [False, True], ids=["remove", "replace"])
def test_full_update_replaces_aliases_in_warm_and_reloaded_storage(tmp_path: Path, kind: Literal["user", "self", "channel"], source: str, replacement: bool) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key=UPDATE_ALIAS_STORAGE_KEY)
        initial = SessionRecord(peers=(PeerCacheEntry(id=71, kind=kind, access_hash=710, username="oldprimary", phone=UPDATE_OLD_PHONE if kind in {"user", "self"} else None, raw={"_miniproto_complete": True, "usernames": ["oldsecondary"]}),))
        await storage.save(initial)
        requests: list[str] = []

        async def remote(request: object) -> object:
            assert isinstance(request, functions.ContactsResolveUsername)
            requests.append(request.username)
            if request.username == "oldprimary":
                return types.ContactsResolvedPeer(peer=types.PeerUser(user_id=99), users=(types.User(id=99, access_hash=990, username="oldprimary"),), chats=())
            raise NotFound("alias requires remote resolution")

        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)
        cache = PeerCache(config, storage, remote)
        manager = UpdateManager(config, storage, remote)
        try:
            assert await cache.resolve_peer("@oldprimary") == Peer(id=71, kind=kind, access_hash=710)
            assert await cache.resolve_peer("@oldsecondary") == Peer(id=71, kind=kind, access_hash=710)
            if kind in {"user", "self"}:
                assert await cache.resolve_peer(UPDATE_OLD_PHONE) == Peer(id=71, kind=kind, access_hash=710)
            await manager.handle_raw_update(container(raw_entity(kind, replacement=replacement), source))
            record = session_record_from_mapping(await storage.load() or {})
            assert len(record.peers) == 1
            peer = record.peers[0]
            assert peer.username == ("newprimary" if replacement else None)
            assert peer.phone is None
            assert peer.access_hash == 717

            async def check_aliases(candidate: PeerCache) -> None:
                before = len(requests)
                if replacement:
                    for alias in ("newprimary", "newsecondary", "othersecondary"):
                        assert await candidate.resolve_peer(f"@{alias}") == Peer(id=71, kind=kind, access_hash=717)
                assert len(requests) == before
                for alias in ("oldsecondary", "inactive"):
                    with pytest.raises(NotFound, match="alias requires remote resolution"):
                        await candidate.resolve_peer(f"@{alias}")
                assert requests[before:] == ["oldsecondary", "inactive"]
                if kind in {"user", "self"}:
                    with pytest.raises(NotFound, match="phone peer is not cached"):
                        await candidate.resolve_peer(UPDATE_OLD_PHONE)
                assert await candidate.resolve_peer("@oldprimary") == Peer(id=99, kind="user", access_hash=990)

            await check_aliases(cache)
            direct = PeerCache(config, InMemorySessionStorage(initial), remote)
            await direct.remember_raw_entities(raw_entity(kind, replacement=replacement))
            await check_aliases(direct)
            await storage.close()
            reloaded = EncryptedSQLiteSessionStorage(path, key=UPDATE_ALIAS_STORAGE_KEY)
            try:
                await check_aliases(PeerCache(config, reloaded, remote))
                reloaded_manager = UpdateManager(config, reloaded, remote)
                await reloaded_manager.handle_raw_update(types.UpdateShort(update=types.UpdateUserStatus(user_id=71, status=types.UserStatusEmpty()), date=101))
                await check_aliases(PeerCache(config, reloaded, remote))
            finally:
                await reloaded.close()
        finally:
            await storage.close()

    event_loop.run(scenario())


@pytest.mark.parametrize("kind", ["user", "self", "channel"])
@pytest.mark.parametrize("replacement", [False, True])
def test_min_update_preserves_full_hash_and_only_refreshes_channel_aliases(tmp_path: Path, kind: Literal["user", "self", "channel"], replacement: bool) -> None:
    async def scenario() -> None:
        storage = EncryptedSQLiteSessionStorage(tmp_path / "session.sqlite", key=UPDATE_ALIAS_STORAGE_KEY)
        await storage.save(SessionRecord(peers=(PeerCacheEntry(id=71, kind=kind, access_hash=710, username="oldprimary", phone=UPDATE_OLD_PHONE if kind in {"user", "self"} else None, raw={"_miniproto_complete": True, "usernames": ["oldsecondary"]}),)))

        async def no_remote(request: object) -> object:
            if isinstance(request, functions.ContactsResolveUsername):
                raise NotFound("alias was not cached")
            raise AssertionError(f"unexpected remote request: {type(request).__name__}")

        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)
        try:
            await UpdateManager(config, storage, no_remote).handle_raw_update(container(raw_entity(kind, replacement=replacement, minimal=True), "push"))
            cache = PeerCache(config, storage, no_remote)
            retained = {"oldprimary", "oldsecondary"} if kind != "channel" else ({"newprimary", "newsecondary", "othersecondary"} if replacement else set())
            for alias in ("oldprimary", "oldsecondary", "newprimary", "newsecondary", "othersecondary", "inactive"):
                if alias in retained:
                    assert await cache.resolve_peer(f"@{alias}") == Peer(id=71, kind=kind, access_hash=710)
                else:
                    with pytest.raises(NotFound, match="alias was not cached"):
                        await cache.resolve_peer(f"@{alias}")
            record = session_record_from_mapping(await storage.load() or {})
            assert record.peers[0].access_hash == 710
            if kind in {"user", "self"}:
                assert record.peers[0].phone == UPDATE_OLD_PHONE
                assert await cache.resolve_peer(UPDATE_OLD_PHONE) == Peer(id=71, kind=kind, access_hash=710)
        finally:
            await storage.close()

    event_loop.run(scenario())


OBSERVATION_STORAGE_KEY = b"offline-peer-observation-fixture-key"


OBSERVATION_OLD_PHONE = "+15550103400"


OBSERVATION_NEW_PHONE = "+15550103499"


# fmt: off
def original_peer(peer_id: int = 71) -> PeerCacheEntry:
    return PeerCacheEntry(id=peer_id, kind="user", access_hash=710, username="oldprimary", phone=OBSERVATION_OLD_PHONE, raw={"_miniproto_complete": True, "usernames": ["oldsecondary"]})


def pushed(entity: types.User, *, seq: int = 0) -> types.Updates:
    return types.Updates(updates=(), users=(entity,), chats=(), date=100, seq=seq)


def unrelated_update() -> types.UpdateShort:
    return types.UpdateShort(update=types.UpdateUserStatus(user_id=99, status=types.UserStatusEmpty()), date=101)


@pytest.mark.parametrize("route", ["history", "message", "media"])
@pytest.mark.parametrize("replace_username", [False, True], ids=["remove", "replace"])
def test_rpc_correction_survives_cursor_persistence_and_reload(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, route: str, replace_username: bool) -> None:
    async def scenario() -> None:
        path = tmp_path / "session.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key=OBSERVATION_STORAGE_KEY)
        await storage.save(SessionRecord(peers=(original_peer(),)))
        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)
        client = Client(config)
        corrected_username = "corrected" if replace_username else None
        correction = types.User(id=71, access_hash=717, username=corrected_username, usernames=(types.Username(username="correctedsecondary", active=True),) if replace_username else None)
        requests: list[object] = []

        async def remote(request: object, **kwargs: object) -> object:
            del kwargs
            requests.append(request)
            if isinstance(request, functions.ContactsResolveUsername):
                raise NotFound("alias needs remote resolution")
            if isinstance(request, functions.UpdatesGetState):
                return types.UpdatesState(pts=0, qts=0, date=102, seq=0, unread_count=0)
            if isinstance(request, functions.MessagesGetHistory):
                return types.MessagesMessages(messages=(), users=(correction,), chats=(), topics=())
            assert isinstance(request, functions.MessagesSendMessage | functions.MessagesSendMedia)
            return pushed(correction)

        monkeypatch.setattr(client, "_invoke_via_sender", remote)

        async def assert_correction(cache: PeerCache) -> None:
            expected = Peer(id=71, kind="user", access_hash=717)
            assert await cache.resolve_peer(71) == expected
            if corrected_username is not None:
                assert await cache.resolve_peer(f"@{corrected_username}") == expected
                assert await cache.resolve_peer("@correctedsecondary") == expected
            for alias in ("oldprimary", "oldsecondary"):
                with pytest.raises(NotFound, match="alias needs remote resolution"):
                    await cache.resolve_peer(f"@{alias}")
            with pytest.raises(NotFound, match="phone peer is not cached"):
                await cache.resolve_peer(OBSERVATION_OLD_PHONE)

        try:
            await client.connect()
            assert await client.resolve_peer("@oldprimary") == Peer(id=71, kind="user", access_hash=710)
            assert await client.resolve_peer(OBSERVATION_OLD_PHONE) == Peer(id=71, kind="user", access_hash=710)
            destination = Peer(id=71, kind="user", access_hash=710)
            if route == "history":
                await client.get_history(destination)
            elif route == "message":
                await client.send_message(destination, "offline fixture", random_id=34)
            else:
                document = types.Document(id=340, access_hash=341, file_reference=b"offline-reference", date=100, mime_type="application/octet-stream", size=1, dc_id=2, attributes=())
                await client.send_file(destination, encode_file_id(document), caption="offline fixture", random_id=34)
            assert isinstance(requests[0], {"history": functions.MessagesGetHistory, "message": functions.MessagesSendMessage, "media": functions.MessagesSendMedia}[route])
            await assert_correction(client._peer_cache)
            corrected_record = session_record_from_mapping(await storage.load() or {})
            corrected_peer = corrected_record.peers[0]
            assert corrected_peer.username == corrected_username
            assert corrected_peer.phone is None
            peers_revision = client._storage.domain_revisions()["peers"]

            await client._handle_raw_update(unrelated_update())
            await client._update_manager.sync_state()

            assert session_record_from_mapping(await storage.load() or {}).peers == (corrected_peer,)
            assert client._storage.domain_revisions()["peers"] == peers_revision
            await assert_correction(client._peer_cache)
            reloaded = EncryptedSQLiteSessionStorage(path, key=OBSERVATION_STORAGE_KEY)
            try:
                assert session_record_from_mapping(await reloaded.load() or {}).peers == (corrected_peer,)
                await assert_correction(PeerCache(config, reloaded, remote))
            finally:
                await reloaded.close()

            await client._handle_raw_update(pushed(types.User(id=71, min=True, access_hash=999, first_name="Partial")))
            await assert_correction(client._peer_cache)
            newer = types.User(id=71, access_hash=719, username="newest", phone=OBSERVATION_NEW_PHONE, usernames=(types.Username(username="newestsecondary", active=True),))
            await client._handle_raw_update(pushed(newer))
            expected = Peer(id=71, kind="user", access_hash=719)
            for alias in ("@newest", "@newestsecondary", OBSERVATION_NEW_PHONE):
                assert await client.resolve_peer(alias) == expected
            with pytest.raises(NotFound, match="alias needs remote resolution"):
                await client.resolve_peer("@correctedsecondary")
            await client.disconnect()
            reloaded = EncryptedSQLiteSessionStorage(path, key=OBSERVATION_STORAGE_KEY)
            try:
                cache = PeerCache(config, reloaded, remote)
                for alias in ("@newest", "@newestsecondary", OBSERVATION_NEW_PHONE):
                    assert await cache.resolve_peer(alias) == expected
            finally:
                await reloaded.close()
        finally:
            await client.disconnect()

    event_loop.run(scenario())


@pytest.mark.parametrize("rpc_peer_id", [71, 72], ids=["same-peer", "unrelated-peer"])
def test_rpc_correction_during_recovery_only_supersedes_matching_pending_peer(rpc_peer_id: int) -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(update_state=UpdateState(pts=1), peers=(original_peer(71), original_peer(72))))
        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)

        async def remote(request: object) -> object:
            if isinstance(request, functions.ContactsResolveUsername):
                raise NotFound("older pending alias is no longer authoritative")
            assert isinstance(request, functions.UpdatesGetDifference)
            await cache.remember_raw_entities(types.User(id=rpc_peer_id, access_hash=800, username="rpc-corrected"))
            return types.UpdatesDifferenceEmpty(date=102, seq=2)

        cache = PeerCache(config, storage, remote)
        manager = UpdateManager(config, storage, remote)
        await manager.handle_raw_update(pushed(types.User(id=71, access_hash=711, username="envelope"), seq=2))

        peers = {peer.id: peer for peer in session_record_from_mapping(await storage.load() or {}).peers}
        assert peers[71].username == ("rpc-corrected" if rpc_peer_id == 71 else "envelope")
        assert peers[71].access_hash == (800 if rpc_peer_id == 71 else 711)
        assert peers[rpc_peer_id].username == "rpc-corrected"
        assert peers[rpc_peer_id].phone is None
        if rpc_peer_id == 71:
            with pytest.raises(NotFound, match="older pending alias is no longer authoritative"):
                await cache.resolve_peer("@envelope")
        await manager.handle_raw_update(unrelated_update())
        assert session_record_from_mapping(await storage.load() or {}).peers == tuple(peers.values())
        await manager.handle_raw_update(pushed(types.User(id=71, access_hash=719, username="newest")))
        assert await cache.resolve_peer("@newest") == Peer(id=71, kind="user", access_hash=719)

    event_loop.run(scenario())


@pytest.mark.parametrize("channel_difference", [False, True], ids=["global", "channel"])
def test_newer_difference_entity_wins_over_envelope_with_shared_baseline( channel_difference: bool) -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(update_state=UpdateState(pts=1), peers=(original_peer(), PeerCacheEntry(id=8, kind="channel", access_hash=88))))
        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)
        newest = types.User(id=71, access_hash=719, username="difference", phone=OBSERVATION_NEW_PHONE)

        async def remote(request: object) -> object:
            if channel_difference:
                assert isinstance(request, functions.UpdatesGetChannelDifference)
                return types.UpdatesChannelDifference(final=True, pts=2, new_messages=(), other_updates=(), chats=(), users=(newest,))
            assert isinstance(request, functions.UpdatesGetDifference)
            return types.UpdatesDifference(new_messages=(), new_encrypted_messages=(), other_updates=(), chats=(), users=(newest,), state=types.UpdatesState(pts=0, qts=0, date=102, seq=2, unread_count=0))

        manager = UpdateManager(config, storage, remote)
        updates = (types.UpdateChannelTooLong(channel_id=8, pts=1),) if channel_difference else ()
        envelope = types.Updates(updates=updates, users=(types.User(id=71, access_hash=711, username="envelope"),), chats=(), date=100, seq=0 if channel_difference else 2)
        await manager.handle_raw_update(envelope)
        cache = PeerCache(config, storage, remote)
        expected = Peer(id=71, kind="user", access_hash=719)
        assert await cache.resolve_peer("@difference") == expected
        assert await cache.resolve_peer(OBSERVATION_NEW_PHONE) == expected
        peer = next(peer for peer in session_record_from_mapping(await storage.load() or {}).peers if peer.id == 71)
        assert peer.username == "difference"
        assert peer.phone == OBSERVATION_NEW_PHONE
        assert peer.raw is not None and peer.raw["_miniproto_complete"] is True

    event_loop.run(scenario())


@pytest.mark.parametrize("partial_field", ["name", "phone", "username"])
def test_partial_observation_during_recovery_does_not_block_independent_alias_removals(tmp_path: Path, partial_field: str) -> None:
    async def scenario() -> None:
        path = tmp_path / "partial.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key=OBSERVATION_STORAGE_KEY)
        await storage.save(SessionRecord(update_state=UpdateState(pts=1), peers=(original_peer(),)))
        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)

        async def remote(request: object) -> object:
            if isinstance(request, functions.ContactsResolveUsername):
                raise NotFound("retired alias requires remote resolution")
            assert isinstance(request, functions.UpdatesGetDifference)
            if partial_field == "name":
                await cache._save_entries((PeerCacheEntry(id=71, kind="user", raw={"first_name": "Newer partial"}),))
            elif partial_field == "phone":
                await UpdateManager(config, storage, remote).handle_raw_update(types.UpdateUserPhone(user_id=71, phone=OBSERVATION_NEW_PHONE))
            else:
                await UpdateManager(config, storage, remote).handle_raw_update(types.UpdateUserName(user_id=71, first_name="", last_name="", usernames=(types.Username(username="partialprimary", active=True),)))
            return types.UpdatesDifferenceEmpty(date=102, seq=2)

        cache = PeerCache(config, storage, remote)

        async def check(candidate: PeerCache) -> None:
            assert await candidate.resolve_peer(71) == Peer(id=71, kind="user", access_hash=711)
            for alias in ("oldprimary", "oldsecondary"):
                with pytest.raises(NotFound, match="retired alias requires remote resolution"):
                    await candidate.resolve_peer(f"@{alias}")
            with pytest.raises(NotFound, match="phone peer is not cached"):
                await candidate.resolve_peer(OBSERVATION_OLD_PHONE)
            if partial_field == "phone":
                assert await candidate.resolve_peer(OBSERVATION_NEW_PHONE) == Peer(id=71, kind="user", access_hash=711)
            if partial_field == "username":
                assert await candidate.resolve_peer("@partialprimary") == Peer(id=71, kind="user", access_hash=711)

        try:
            assert await cache.resolve_peer("@oldsecondary") == Peer(id=71, kind="user", access_hash=710)
            manager = UpdateManager(config, storage, remote)
            await manager.handle_raw_update(pushed(types.User(id=71, access_hash=711, first_name="Older full"), seq=2))
            record = session_record_from_mapping(await storage.load() or {})
            peer = record.peers[0]
            assert peer.username == ("partialprimary" if partial_field == "username" else None)
            assert peer.phone == (OBSERVATION_NEW_PHONE if partial_field == "phone" else None)
            assert peer.access_hash == 711
            if partial_field == "name":
                assert peer.raw is not None and peer.raw["first_name"] == "Newer partial"
                assert peer.raw.get("title") != "Older full"
            await check(cache)
            await storage.close()
            reloaded = EncryptedSQLiteSessionStorage(path, key=OBSERVATION_STORAGE_KEY)
            try:
                assert session_record_from_mapping(await reloaded.load() or {}).peers == (peer,)
                await check(PeerCache(config, reloaded, remote))
            finally:
                await reloaded.close()
        finally:
            await storage.close()

    event_loop.run(scenario())


@pytest.mark.parametrize("concurrent", ["partial", "full", "full-then-partial"])
def test_first_full_peer_survives_concurrent_partial_insert(tmp_path: Path, concurrent: str) -> None:
    async def scenario() -> None:
        path = tmp_path / "first-peer.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key=OBSERVATION_STORAGE_KEY)
        await storage.save(SessionRecord(update_state=UpdateState(pts=1)))
        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)
        concurrent_peer: PeerCacheEntry | None = None
        recovery_requests = 0

        async def remote(request: object) -> object:
            nonlocal concurrent_peer, recovery_requests
            if isinstance(request, functions.ContactsResolveUsername):
                raise NotFound("alias absent from newer full observation")
            assert isinstance(request, functions.UpdatesGetDifference)
            recovery_requests += 1
            assert not session_record_from_mapping(await storage.load() or {}).peers
            if concurrent != "partial":
                await cache.remember_raw_entities(types.User(id=71, access_hash=800, first_name="Newer full"))
            if concurrent != "full":
                await cache.remember_raw_entities(types.User(id=71, min=True, access_hash=999, first_name="Partial"))
            concurrent_peer = session_record_from_mapping(await storage.load() or {}).peers[0]
            return types.UpdatesDifferenceEmpty(date=102, seq=2)

        cache = PeerCache(config, storage, remote)

        async def check(candidate: PeerCache) -> None:
            access_hash = 717 if concurrent == "partial" else 800
            expected = Peer(id=71, kind="user", access_hash=access_hash)
            assert await candidate.resolve_peer(71) == expected
            assert await candidate.resolve_input_peer(71) == types.InputPeerUser(user_id=71, access_hash=access_hash)
            for alias in ("@newprimary", "@newsecondary"):
                if concurrent == "partial":
                    assert await candidate.resolve_peer(alias) == expected
                else:
                    with pytest.raises(NotFound, match="alias absent from newer full observation"):
                        await candidate.resolve_peer(alias)
            if concurrent == "partial":
                assert await candidate.resolve_peer(OBSERVATION_NEW_PHONE) == expected

        try:
            manager = UpdateManager(config, storage, remote)
            full = types.User(id=71, access_hash=717, first_name="Admitted full", username="newprimary", phone=OBSERVATION_NEW_PHONE, usernames=(types.Username(username="newsecondary", active=True),))  # fmt: skip
            await manager.handle_raw_update(pushed(full, seq=2))
            assert recovery_requests == 1
            record = session_record_from_mapping(await storage.load() or {})
            assert record.update_state is not None and record.update_state.seq == 2
            assert len(record.peers) == 1
            peer = record.peers[0]
            if concurrent == "partial":
                assert peer.access_hash == 717
                assert peer.username == "newprimary"
                assert peer.raw is not None and peer.raw["_miniproto_complete"] is True
                assert peer.raw["first_name"] == "Partial"
            else:
                assert peer == concurrent_peer
            await check(cache)
            await storage.close()
            reloaded = EncryptedSQLiteSessionStorage(path, key=OBSERVATION_STORAGE_KEY)
            try:
                assert session_record_from_mapping(await reloaded.load() or {}).peers == record.peers
                await check(PeerCache(config, reloaded, remote))
            finally:
                await reloaded.close()
        finally:
            await storage.close()

    event_loop.run(scenario())


@pytest.mark.parametrize("full_source", ["rpc", "push"])
@pytest.mark.parametrize("partial_count", [1, 3])
def test_full_alias_absence_authority_survives_later_partials_and_reload(tmp_path: Path, full_source: str, partial_count: int) -> None:
    async def scenario() -> None:
        path = tmp_path / "full-then-partial.sqlite"
        storage = EncryptedSQLiteSessionStorage(path, key=OBSERVATION_STORAGE_KEY)
        await storage.save(SessionRecord(update_state=UpdateState(pts=1), peers=(original_peer(),)))
        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)
        authoritative: PeerCacheEntry | None = None

        async def remote(request: object) -> object:
            nonlocal authoritative
            if isinstance(request, functions.ContactsResolveUsername):
                raise NotFound("alias absent from newer full observation")
            assert isinstance(request, functions.UpdatesGetDifference)
            full = types.User(id=71, access_hash=800, username="rpc-corrected")
            if full_source == "rpc":
                await cache.remember_raw_entities(full)
            else:
                await UpdateManager(config, storage, remote).handle_raw_update(pushed(full))
            partials = (PeerCacheEntry(id=71, kind="user", raw={"first_name": "Later partial"}), PeerCacheEntry(id=71, kind="user", username="partial-alias"), PeerCacheEntry(id=71, kind="user", phone=OBSERVATION_NEW_PHONE))
            for partial in partials[:partial_count]:
                await cache._save_entries((partial,))
            authoritative = session_record_from_mapping(await storage.load() or {}).peers[0]
            return types.UpdatesDifferenceEmpty(date=102, seq=2)

        cache = PeerCache(config, storage, remote)

        async def check(candidate: PeerCache) -> None:
            for alias in ("envelope", "oldprimary", "oldsecondary"):
                with pytest.raises(NotFound, match="alias absent from newer full observation"):
                    await candidate.resolve_peer(f"@{alias}")
            active = "rpc-corrected" if partial_count == 1 else "partial-alias"
            assert await candidate.resolve_peer(f"@{active}") == Peer(id=71, kind="user", access_hash=800)
            if partial_count == 3:
                assert await candidate.resolve_peer(OBSERVATION_NEW_PHONE) == Peer(id=71, kind="user", access_hash=800)

        try:
            manager = UpdateManager(config, storage, remote)
            await manager.handle_raw_update(pushed(types.User(id=71, access_hash=711, username="envelope"), seq=2))
            await check(cache)
            assert authoritative is not None
            assert authoritative.raw is not None and authoritative.raw["first_name"] == "Later partial"
            assert session_record_from_mapping(await storage.load() or {}).peers == (authoritative,)
            await storage.close()
            reloaded = EncryptedSQLiteSessionStorage(path, key=OBSERVATION_STORAGE_KEY)
            try:
                assert session_record_from_mapping(await reloaded.load() or {}).peers == (authoritative,)
                await check(PeerCache(config, reloaded, remote))
            finally:
                await reloaded.close()
        finally:
            await storage.close()

    event_loop.run(scenario())


def test_logged_out_push_allowlist_preserves_notifications_without_account_state() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10, qts=2, seq=3, date=50)
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
        manager = client._update_manager
        delivered: list[Update] = []
        config_changes: list[object] = []
        manager.on(Update, delivered.append)
        manager.on_config_change = config_changes.append
        allowed = (
            types.UpdateLoginToken(),
            types.UpdateSentPhoneCode(sent_code=types.AuthSentCodeSuccess(authorization=types.AuthAuthorization(user=types.User(id=90)))),
            types.UpdateConfig(),
            types.UpdateDcOptions(dc_options=()),
            types.UpdateLangPackTooLong(lang_code="fr"),
            types.UpdateLangPack(difference=types.LangPackDifference(lang_code="fr", from_version=1, version=2, strings=())),
        )
        blocked = (types.UpdateConfig(), types.UpdateChannelTooLong(channel_id=222, pts=3), types.UpdateNewMessage(message=raw_message(44, "private"), pts=11, pts_count=1))
        for payload in (types.UpdatesTooLong(), short_message(1, "private"), types.UpdateShort(update=blocked[-1], date=100), types.Updates(updates=blocked[1:], users=(), chats=(), seq=4, date=90)):
            assert filter_logged_out_updates(payload) is None
        before = await storage.load()
        for envelope in (types.UpdatesCombined(updates=(*allowed, *blocked[1:]), users=(types.User(id=90, access_hash=900),), chats=(types.ChannelForbidden(id=222, access_hash=333, title="channel"),), seq_start=80, seq=86, date=101), types.UpdateShort(update=allowed[0], date=110), allowed[-1]):
            filtered = filter_logged_out_updates(envelope)
            assert filtered is not None
            await manager.handle_raw_update(filtered)
        assert [event.raw for event in delivered] == [*allowed, allowed[0], allowed[-1]]
        assert delivered[0].date == datetime.fromtimestamp(101, UTC)
        assert config_changes == list(allowed[2:4])
        assert await storage.load() == before
        assert client.update_requests == []

    run(scenario())


def test_independent_message_boxes_apply_before_seq_gap_and_stale_envelope_filter() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10, qts=8, seq=3, date=60)
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [types.UpdatesDifferenceEmpty(date=90, seq=4)])
        delivered: list[Update] = []
        client.on(Update, delivered.append)
        first = types.UpdateNewMessage(message=raw_message(101, "first"), pts=11, pts_count=1)
        second = types.UpdateNewMessage(message=raw_message(102, "second"), pts=12, pts_count=1)
        bot = types.UpdateChannelParticipant(channel_id=71, date=75, actor_id=3, user_id=4, qts=9)
        notice = types.UpdateChannel(channel_id=72)
        await client._handle_raw_update(types.UpdatesCombined(updates=(notice, second, bot, first), users=(), chats=(), seq_start=5, seq=8, date=102))
        assert [event.raw for event in delivered] == [first, bot, second, notice]
        assert len(client.update_requests) == 1
        request = client.update_requests[0]
        assert isinstance(request, functions.UpdatesGetDifference)
        assert (request.pts, request.qts, request.date) == (12, 9, 60)
        third = types.UpdateNewMessage(message=raw_message(103, "third"), pts=13, pts_count=1)
        await client._handle_raw_update(types.UpdatesCombined(updates=(notice, third), users=(types.User(id=75),), chats=(), seq_start=8, seq=10, date=150))
        assert [event.raw for event in delivered] == [first, bot, second, notice, third]
        record = session_record_from_mapping(await storage.load() or {})
        assert record.update_state == UpdateState(pts=13, qts=9, seq=8, date=datetime.fromtimestamp(102, UTC))
        assert record.peers == ()
        assert len(client.update_requests) == 1

    run(scenario())


def test_only_accepted_updates_containers_move_the_global_sequence_date() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10, qts=3, seq=5, date=50)
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
        await client._handle_raw_update(short_message(1, "short", pts=11, date=80))
        await client._handle_raw_update(types.UpdateShort(update=types.UpdateBotStopped(user_id=42, stopped=True, date=102, qts=4), date=103))
        cursor = client._update_manager._current_cursor()
        assert (cursor.pts, cursor.qts, cursor.seq, cursor.date.timestamp()) == (11, 4, 5, 50)
        await client._handle_raw_update(types.Updates(updates=(), users=(), chats=(), date=88, seq=0))
        await client._handle_raw_update(types.Updates(updates=(), users=(), chats=(), date=90, seq=4))
        cursor = client._update_manager._current_cursor()
        assert (cursor.seq, cursor.date.timestamp()) == (5, 88)
        assert client.update_requests == []

    run(scenario())


@pytest.mark.parametrize("short_kind", ["direct", "group", "mention", "forward", "via_bot"])
def test_missing_short_message_references_recover_once_for_signed_in_accounts(short_kind: str) -> None:
    async def scenario() -> None:
        peers = () if short_kind == "direct" else (PeerCacheEntry(kind="user", id=42, access_hash=777),)
        storage = InMemorySessionStorage(SessionRecord(user=UserIdentity(id=100), update_state=UpdateState(pts=10), peers=peers))
        group = types.Chat(id=75, title="group", photo=types.ChatPhotoEmpty(), date=90, participants_count=3, version=1)
        users = tuple(types.User(id=user_id, access_hash=user_id + 100) for user_id in (42, 44))
        full = types.Message(id=7, message="hello", date=100, peer_id=types.PeerChat(chat_id=75) if short_kind == "group" else types.PeerUser(user_id=42))
        diff = types.UpdatesDifference(new_messages=(full,), new_encrypted_messages=(), other_updates=(), chats=(group,), users=users, state=types.UpdatesState(pts=11, qts=0, seq=0, date=100, unread_count=0))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [diff])
        delivered: list[Update] = []
        client.on(Update, delivered.append)
        for pts in (11, 12):
            if short_kind == "group":
                update = types.UpdateShortChatMessage(id=pts-4, chat_id=75, from_id=42, message="hello", date=100, pts=pts, pts_count=1)
            else:
                update = types.UpdateShortMessage(id=pts-4, user_id=42, message="hello", date=100, pts=pts, pts_count=1, entities=(types.MessageEntityMentionName(offset=0, length=5, user_id=44),) if short_kind == "mention" else None, via_bot_id=44 if short_kind == "via_bot" else None, fwd_from=types.MessageFwdHeader(date=70, from_id=types.PeerUser(user_id=44)) if short_kind == "forward" else None)
            await client._handle_raw_update(update)
        assert [event.raw for event in delivered] == [full, update]
        assert len(client.update_requests) == 1
        request = client.update_requests[0]
        assert isinstance(request, functions.UpdatesGetDifference) and request.pts == 10
        assert client._update_manager._current_cursor().pts == 12

    run(scenario())


def channel_dialog(channel_id: int, pts: int) -> types.Dialog:
    return types.Dialog(peer=types.PeerChannel(channel_id=channel_id), top_message=123, read_inbox_max_id=0, read_outbox_max_id=0, unread_count=0, unread_mentions_count=0, unread_reactions_count=0, unread_poll_votes_count=0, notify_settings=types.PeerNotifySettings(), pts=pts)


def channel_info(channel_id: int, pts: int) -> types.MessagesChatFull:
    full = types.ChannelFull(id=channel_id, about="", read_inbox_max_id=0, read_outbox_max_id=0, unread_count=0, chat_photo=types.PhotoEmpty(id=1), notify_settings=types.PeerNotifySettings(), bot_info=(), pts=pts)
    return types.MessagesChatFull(full_chat=full, chats=(types.Channel(id=channel_id, access_hash=900, title="full", photo=types.ChatPhotoEmpty(), date=100),), users=())


@pytest.mark.parametrize("source", ["dialogs", "slice", "peer_dialogs", "full", "history", "topics"])
def test_rpc_channel_snapshots_seed_missing_state_without_skipping_history(source: str) -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=100, seq=7)
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
        manager = client._update_manager
        destination = types.InputChannel(channel_id=123, access_hash=900)
        request = functions.ChannelsGetMessages(channel=destination, id=())
        for pts in (40, 100):
            dialogs = (channel_dialog(123, pts),)
            chats = (types.Channel(id=123, access_hash=900, title="channel", photo=types.ChatPhotoEmpty(), date=100),)
            if source == "dialogs":
                result = types.MessagesDialogs(dialogs=dialogs, chats=chats, messages=(), users=())
            elif source == "slice":
                result = types.MessagesDialogsSlice(count=1, dialogs=dialogs, chats=chats, messages=(), users=())
            elif source == "peer_dialogs":
                result = types.MessagesPeerDialogs(dialogs=dialogs, chats=chats, messages=(), users=(), state=types.UpdatesState(pts=999, qts=9, date=500, seq=8, unread_count=0))
            elif source == "full":
                result = channel_info(123, pts)
            elif source == "history":
                result = types.MessagesChannelMessages(pts=pts, count=0, messages=(), chats=chats, users=(), topics=())
            else:
                result = types.MessagesForumTopics(pts=pts, count=0, topics=(), messages=(), chats=chats, users=())
            await manager._feed_rpc_result(request, result)
        persisted = session_record_from_mapping(await storage.load() or {})
        assert persisted.metadata["updates"]["channels"]["123"]["pts"] == 40
        assert (persisted.update_state.pts, persisted.update_state.seq, persisted.update_state.qts) == (100, 7, 0)
        assert persisted.peers[0].access_hash == 900
        client.responses.append(types.UpdatesChannelDifferenceEmpty(final=True, pts=44))
        await manager.handle_raw_update(types.UpdateChannelTooLong(channel_id=123, pts=45))
        assert len(client.update_requests) == 1
        query = client.update_requests[0]
        assert isinstance(query, functions.UpdatesGetChannelDifference)
        assert query.pts == 40 and query.channel == destination

    run(scenario())


def test_local_counter_results_unwrap_requests_and_target_the_right_message_box() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(update_state=UpdateState(pts=10), metadata={"updates": {"channels": {"123": {"pts": 50}}}}))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
        manager = client._update_manager
        channel = types.InputChannel(channel_id=123, access_hash=900)
        peer = types.InputPeerChannel(channel_id=123, access_hash=900)
        wrapped = functions.InvokeAfterMsg(msg_id=77, query=functions.ChannelsDeleteMessages(channel=channel, id=(1, 2)))
        await manager._feed_rpc_result(wrapped, types.MessagesAffectedMessages(pts=52, pts_count=2))
        await manager._feed_rpc_result(functions.MessagesDeletePhoneCallHistory(), types.MessagesAffectedFoundMessages(pts=11, pts_count=1, offset=0, messages=(55,)))
        await manager._feed_rpc_result(functions.MessagesDeleteSavedHistory(peer=peer, max_id=8), types.MessagesAffectedHistory(pts=12, pts_count=1, offset=0))
        await manager._feed_rpc_result(functions.MessagesDeleteSavedHistory(parent_peer=peer, peer=types.InputPeerSelf(), max_id=8), types.MessagesAffectedHistory(pts=53, pts_count=1, offset=0))
        await manager._feed_rpc_result(functions.MessagesSendMessage(peer=peer, message="hi", random_id=456), types.UpdateShortSentMessage(id=3, pts=54, pts_count=1, date=120))
        assert (manager._current_cursor().pts, manager._current_cursor().channel_cursor(123).pts) == (12, 54)
        assert manager._raw_updates.empty()
        assert client.update_requests == []

    run(scenario())


@pytest.mark.parametrize("kind", ["payment", "invite", "join"])
def test_rpc_embedded_updates_are_applied_and_delivered_once(kind: str) -> None:
    async def scenario() -> None:
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage_with_state(pts=10)))
        manager = client._update_manager
        update = types.UpdateNewMessage(message=raw_message(15, "reply"), pts=11, pts_count=1)
        envelope = types.Updates(updates=(update,), users=(), chats=(), date=150, seq=1)
        if kind == "payment":
            result = types.PaymentsPaymentResult(updates=envelope)
        elif kind == "invite":
            result = types.MessagesInvitedUsers(updates=envelope, missing_invitees=())
        else:
            result = types.MessagesChatInviteJoinResultOk(updates=envelope)
        async with client:
            await manager._feed_rpc_result(object(), result)
            assert (manager._current_cursor().pts, manager._current_cursor().seq) == (11, 1)
            await manager._feed_rpc_result(object(), result)
            iterator = client.iter_updates()
            assert (await asyncio.wait_for(anext(iterator), 1)).raw == update
            with pytest.raises(TimeoutError):
                await asyncio.wait_for(anext(iterator), 0.01)
            assert client.update_requests == []

    run(scenario())


@pytest.mark.parametrize("stage", ["load", "state", "difference", "peer", "before_mutate", "after_mutate"])
def test_login_change_discards_inflight_cursor_and_waiting_old_account_updates(stage: str) -> None:
    async def scenario() -> None:
        entered = asyncio.Event()
        release = asyncio.Event()

        async def pause(boundary: str) -> None:
            if stage == boundary:
                entered.set()
                await release.wait()

        class PausingStorage(InMemorySessionStorage):
            async def load(self):
                payload = await super().load()
                await pause("load")
                return payload

            async def mutate(self, transform):
                await pause("before_mutate")
                payload = await super().mutate(transform)
                await pause("after_mutate")
                return payload

        original = SessionRecord(user=UserIdentity(id=4), update_state=UpdateState(pts=10), peers=(PeerCacheEntry(kind="channel", id=123, access_hash=900),), metadata={"updates": {"recent_update_keys": ["old-event"]}})
        replacement = SessionRecord(user=UserIdentity(id=5), update_state=UpdateState(pts=30), metadata={"updates": {"recent_update_keys": ["new-event"]}})
        storage = PausingStorage(original)
        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)

        async def remote(request: object) -> object:
            if isinstance(request, functions.UpdatesGetState):
                await pause("state")
                return types.UpdatesState(pts=11, qts=2, date=100, seq=1, unread_count=0)
            if isinstance(request, functions.ChannelsGetFullChannel):
                await pause("peer")
                return channel_info(123, 80)
            assert isinstance(request, functions.UpdatesGetDifference)
            await pause("difference")
            return types.UpdatesDifferenceEmpty(seq=2, date=155)

        manager = UpdateManager(config, storage, remote)
        delivered: list[Update] = []
        manager.on(Update, delivered.append)
        config_changes: list[object] = []
        manager.on_config_change = config_changes.append
        stale = types.UpdateNewMessage(message=raw_message(7, "old"), pts=11, pts_count=1)
        if stage == "state":
            inflight = asyncio.create_task(manager.sync_state())
        elif stage == "difference":
            inflight = asyncio.create_task(manager.handle_raw_update(types.UpdatesTooLong()))
        elif stage == "peer":
            inflight = asyncio.create_task(manager.handle_raw_update(types.UpdateChannelTooLong(channel_id=123)))
        else:
            inflight = asyncio.create_task(manager.handle_raw_update(types.Updates(updates=(stale, types.UpdateConfig()), chats=(), users=(types.User(id=7),), date=103, seq=1)))
        await asyncio.wait_for(entered.wait(), 1)
        waiting = asyncio.create_task(manager.handle_raw_update(stale))
        await asyncio.sleep(0)
        manager._invalidate_login()
        await storage.save(replacement)
        release.set()
        if stage == "state":
            with pytest.raises(ClientDisconnected, match="login changed"):
                await inflight
        else:
            await inflight
        await waiting
        assert session_record_from_mapping(await storage.load() or {}) == replacement
        assert manager._cursor is None and manager._account is None
        assert manager._duplicates.keys() == ()
        assert not delivered and not config_changes
        current = types.UpdateNewMessage(message=raw_message(7, "new"), pts=31, pts_count=1)
        await manager.handle_raw_update(current)
        assert [event.raw for event in delivered] == [current]
        assert manager._current_cursor().pts == 31
        assert manager._current_cursor().channel_cursors == ()
        assert manager._duplicates.keys() == ("new-event", "message|user:42|7")

    run(scenario())


def test_login_change_drops_blocked_raw_and_public_queue_writes_and_retains_subscribers() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10)
        manager = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage, update_queue_size=1, update_queue_overflow="wait"))._update_manager
        await manager.emit_update(public_message("queued"))
        public_waiter = asyncio.create_task(manager.emit_update(public_message("waiting")))
        await manager.feed_raw_update(short_message(1, "old queued", pts=11))
        raw_waiter = asyncio.create_task(manager.feed_raw_update(short_message(2, "old waiting", pts=12)))
        await asyncio.sleep(0)
        assert not raw_waiter.done() and not public_waiter.done()
        manager._invalidate_login()
        await asyncio.wait_for(asyncio.gather(public_waiter, raw_waiter), 1)
        assert manager._updates.empty() and manager._raw_updates.empty()
        received: list[Update] = []
        manager.on(Update, received.append)
        iterator = manager.iter_updates()
        pending = asyncio.create_task(anext(iterator))
        await asyncio.sleep(0)
        manager._invalidate_login()
        fresh = public_message("fresh")
        await manager.emit_update(fresh)
        assert await asyncio.wait_for(pending, 1) == fresh
        assert received == [fresh]
        await iterator.aclose()

    run(scenario())


@pytest.mark.parametrize("stream", ["common", "channel"])
@pytest.mark.parametrize("failure", ["replication", "lag", "connection"])
def test_live_gap_retries_original_mailbox_without_another_push(monkeypatch: pytest.MonkeyPatch, stream: str, failure: str) -> None:
    monkeypatch.setattr("miniproto.updates.manager._INITIAL_RECOVERY_RETRY_DELAY", 0.001)

    async def scenario() -> None:
        if stream == "common":
            storage = storage_with_state(pts=10)
            current = types.UpdateDeleteMessages(messages=(7,), pts=13, pts_count=1)
            behind = types.UpdatesDifferenceEmpty(date=101, seq=0)
            final = types.UpdatesDifference(new_messages=(), new_encrypted_messages=(), other_updates=(), users=(), chats=(), state=types.UpdatesState(pts=12, qts=0, seq=0, date=102, unread_count=0))
        else:
            storage = storage_with_channel_state(pts=10)
            current = types.UpdateDeleteChannelMessages(channel_id=123, messages=(7,), pts=13, pts_count=1)
            behind = types.UpdatesChannelDifferenceEmpty(final=True, pts=10)
            final = types.UpdatesChannelDifferenceEmpty(final=True, pts=12)
        failed = {"replication": RpcError("PERSISTENT_TIMESTAMP_OUTDATED", code=500), "lag": behind, "connection": ConnectionError("disconnected")}[failure]
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [failed, final])
        manager = client._update_manager
        await manager.start()
        try:
            await manager.feed_raw_update(current)
            event = await asyncio.wait_for(anext(manager.iter_updates()), 1)
            assert event.raw == current
            assert len(client.update_requests) == 2
            request_type = functions.UpdatesGetDifference if stream == "common" else functions.UpdatesGetChannelDifference
            for request in client.update_requests:
                assert isinstance(request, request_type) and request.pts == 10
            assert manager._difference_timer is None
        finally:
            await manager.stop()

    run(scenario())


def test_flood_wait_does_not_immediately_replay_or_survive_logout() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10)
        requests: list[object] = []
        attempted = asyncio.Event()

        async def flooded(request: object) -> object:
            requests.append(request)
            attempted.set()
            raise FloodWait(30)

        manager = UpdateManager(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), storage, flooded)
        await manager.start()
        try:
            before = asyncio.get_running_loop().time()
            manager._request_difference()
            await asyncio.wait_for(attempted.wait(), 1)
            scheduled = manager._difference_timer
            assert scheduled is not None and scheduled.when() >= before + 29
            manager._request_difference()
            await asyncio.sleep(0)
            assert len(requests) == 1
            manager._invalidate_login()
            assert scheduled.cancelled()
            assert manager._difference_timer is None
            assert manager._raw_updates.empty() and not manager._deferred
        finally:
            await manager.stop()

    run(scenario())


def test_inaccessible_channel_does_not_abort_account_difference_or_advance_channel() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(update_state=UpdateState(pts=10), peers=(PeerCacheEntry(id=123, kind="channel", access_hash=900),), metadata={"updates":{"channels":{"123":{"pts":5}}}}))
        message = raw_message(9, "retained")
        update = types.UpdateBotStopped(user_id=91, stopped=True, date=110, qts=1)
        state = types.UpdatesState(pts=11, qts=1, seq=7, date=110, unread_count=0)
        diff = types.UpdatesDifference(new_messages=(message,), new_encrypted_messages=(), other_updates=(types.UpdateChannelTooLong(channel_id=123, pts=100), update), users=(), chats=(), state=state)
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [diff, RpcError("CHANNEL_PRIVATE", code=406)])
        received: list[Update] = []
        client.on(Update, received.append)
        await client._handle_raw_update(types.UpdatesTooLong())
        assert [event.raw for event in received] == [message, update]
        cursor = client._update_manager._current_cursor()
        assert (cursor.pts, cursor.qts, cursor.seq, cursor.channel_cursor(123).pts) == (11, 1, 7, 5)
        assert len(client.update_requests) == 2

    run(scenario())


@pytest.mark.parametrize("channel", [False, True])
def test_invalid_cursor_refetches_the_correct_state_once_and_avoids_recursive_rpc_locking(channel: bool) -> None:
    async def scenario() -> None:
        storage = storage_with_channel_state() if channel else storage_with_state(pts=10)
        responses: list[object] = [RpcError("PERSISTENT_TIMESTAMP_INVALID", code=400)]
        requests: list[object] = []
        if channel:
            responses.extend((channel_info(123, 70), types.UpdatesChannelDifferenceEmpty(final=True, pts=71)))
        else:
            responses.extend((types.UpdatesState(pts=70, qts=3, seq=9, date=100, unread_count=0), types.UpdatesDifferenceEmpty(date=110, seq=10)))

        async def invoke(request: object) -> object:
            requests.append(request)
            result = responses.pop(0)
            if isinstance(result, BaseException):
                raise result
            await manager._feed_rpc_result(request, result)
            return result

        manager = UpdateManager(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), storage, invoke)
        update = types.UpdateChannelTooLong(channel_id=123) if channel else types.UpdatesTooLong()
        await asyncio.wait_for(manager.handle_raw_update(update), 1)
        first, refresh, last = requests
        cursor = manager._current_cursor()
        if channel:
            assert isinstance(refresh, functions.ChannelsGetFullChannel)
            assert isinstance(first, functions.UpdatesGetChannelDifference) and isinstance(last, functions.UpdatesGetChannelDifference)
            assert (first.pts, last.pts, cursor.channel_cursor(123).pts) == (10, 70, 71)
            assert cursor.pts == 0
        else:
            assert isinstance(refresh, functions.UpdatesGetState)
            assert isinstance(first, functions.UpdatesGetDifference) and isinstance(last, functions.UpdatesGetDifference)
            assert (first.pts, last.pts, last.qts, last.date) == (10, 70, 3, 100)
            assert (cursor.pts, cursor.qts, cursor.seq) == (70, 3, 10)

    run(scenario())


@pytest.mark.parametrize("channel", [False, True])
@pytest.mark.parametrize("interrupted", [False, True])
def test_paginated_recovery_commits_pages_before_requery_and_resumes_after_error(channel: bool, interrupted: bool) -> None:
    async def scenario() -> None:
        storage = storage_with_channel_state(pts=10) if channel else storage_with_state(pts=10, qts=2, seq=1, date=60)
        first = raw_channel_message(81, "first", date=101) if channel else raw_message(81, "first", date=101)
        second = raw_channel_message(82, "second", date=102) if channel else raw_message(82, "second", date=102)
        user = types.User(id=91, access_hash=900, first_name="page")
        if channel:
            first_page = types.UpdatesChannelDifference(final=False, new_messages=(first,), other_updates=(), users=(user,), chats=(), pts=11)
            last_page = types.UpdatesChannelDifference(final=True, new_messages=(first, second), other_updates=(), users=(), chats=(), pts=12)
            trigger = types.UpdateChannelTooLong(channel_id=123, pts=25)
        else:
            intermediate = types.UpdatesState(pts=11, qts=3, seq=2, date=101, unread_count=0)
            first_page = types.UpdatesDifferenceSlice(new_messages=(first,), new_encrypted_messages=(), other_updates=(), users=(user,), chats=(), intermediate_state=intermediate)
            last_page = types.UpdatesDifference(new_messages=(first, second), new_encrypted_messages=(), other_updates=(), users=(), chats=(), state=types.UpdatesState(pts=12, qts=4, seq=3, date=102, unread_count=0))
            trigger = types.UpdatesTooLong()
        requests: list[object] = []

        async def remote(request: object) -> object:
            requests.append(request)
            assert isinstance(request, functions.UpdatesGetChannelDifference | functions.UpdatesGetDifference)
            if len(requests) == 1:
                assert request.pts == 10
                return first_page
            saved = session_record_from_mapping(await storage.load() or {})
            assert request.pts == 11
            assert any(peer.kind == "user" and peer.id == 91 and peer.access_hash == 900 for peer in saved.peers)
            if isinstance(request, functions.UpdatesGetDifference):
                assert (request.qts, request.date) == (3, 101)
                assert saved.update_state == UpdateState(pts=11, qts=3, seq=2, date=datetime.fromtimestamp(101, UTC))
            else:
                assert saved.metadata["updates"]["channels"]["123"]["pts"] == 11
            if interrupted and len(requests) == 2:
                raise ConnectionError("page unavailable")
            return last_page

        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)
        manager = UpdateManager(config, storage, remote)
        delivered: list[Update] = []
        manager.on(Update, delivered.append)
        if interrupted:
            with pytest.raises(ConnectionError, match="page unavailable"):
                await manager.handle_raw_update(trigger)
            assert [event.raw for event in delivered] == [first]
            manager = UpdateManager(config, storage, remote)
            manager.on(Update, delivered.append)
        await manager.handle_raw_update(trigger)
        assert [event.raw for event in delivered] == [first, second]
        assert len(requests) == (3 if interrupted else 2)
        cursor = manager._current_cursor()
        assert (cursor.channel_cursor(123).pts if channel else cursor.pts) == 12

    run(scenario())


@pytest.mark.parametrize("channel", [False, True])
def test_nonadvancing_difference_pages_abort_without_marking_messages_delivered(channel: bool) -> None:
    async def scenario() -> None:
        if channel:
            storage = storage_with_channel_state(pts=10)
            trigger = types.UpdateChannelTooLong(channel_id=123)
            response = types.UpdatesChannelDifference(final=False, new_messages=(raw_channel_message(1, "retry"),), other_updates=(), users=(), chats=(), pts=10)
        else:
            storage = storage_with_state(pts=10, date=55)
            trigger = types.UpdatesTooLong()
            response = types.UpdatesDifferenceSlice(new_messages=(raw_message(1, "retry"),), new_encrypted_messages=(), other_updates=(), users=(), chats=(), intermediate_state=types.UpdatesState(pts=10, qts=0, seq=0, date=55, unread_count=0))
        before = await storage.load()
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [response])
        with pytest.raises(RuntimeError, match="made no progress"):
            await client._handle_raw_update(trigger)
        assert len(client.update_requests) == 1
        assert await storage.load() == before
        assert client._update_manager._updates.empty()
        assert client._update_manager._duplicates.keys() == ()

    run(scenario())


@pytest.mark.parametrize("bot", [False, True])
def test_channel_recovery_uses_valid_message_context_or_bot_zero_hash(bot: bool) -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(user=UserIdentity(id=100, is_bot=bot), update_state=UpdateState(pts=10)))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [types.UpdatesChannelDifferenceEmpty(final=True, pts=21)])
        minimal = types.Channel(id=123, min=True, access_hash=444, title="source", photo=types.ChatPhotoEmpty(), date=10)
        message = types.Message(id=7, from_id=types.PeerChannel(channel_id=123), peer_id=types.PeerChat(chat_id=777), date=100, message="context")
        await client._handle_raw_update(types.Updates(updates=(types.UpdateNewMessage(message=message, pts=11, pts_count=1), types.UpdateChannelTooLong(channel_id=123, pts=20)), users=(), chats=(minimal,), seq=1, date=110))
        assert len(client.update_requests) == 1
        request = client.update_requests[0]
        assert isinstance(request, functions.UpdatesGetChannelDifference)
        expected = types.InputChannel(channel_id=123, access_hash=0) if bot else types.InputChannelFromMessage(peer=types.InputPeerChat(chat_id=777), msg_id=7, channel_id=123)
        assert request.channel == expected
        saved = session_record_from_mapping(await storage.load() or {})
        assert saved.peers[0].access_hash is None
        assert (saved.peers[0].raw or {})["_miniproto_min_access_hash"] == 444
        reopened = UpdateManager(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), storage, client.invoke)
        await reopened._ensure_loaded()
        assert await reopened._input_channel_for_channel(123) == expected
        assert reopened._current_cursor().entities[0].to_peer_cache_entry() == saved.peers[0]

    run(scenario())


def test_bot_channel_recovery_needs_no_cached_entry_and_user_session_never_synthesizes_a_hash() -> None:
    async def scenario() -> None:
        for bot in (False, True):
            storage = InMemorySessionStorage(SessionRecord(user=UserIdentity(id=100, is_bot=bot), update_state=UpdateState(pts=10)))
            client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [types.UpdatesChannelDifferenceEmpty(final=True, pts=15)])
            await client._handle_raw_update(types.UpdateChannelTooLong(channel_id=123, pts=12))
            if bot:
                assert len(client.update_requests) == 1
                request = client.update_requests[0]
                assert isinstance(request, functions.UpdatesGetChannelDifference)
                assert request.channel == types.InputChannel(channel_id=123, access_hash=0)
                assert request.pts == 12
                assert client._update_manager._current_cursor().channel_cursor(123).pts == 15
            else:
                assert not client.update_requests

    run(scenario())


@pytest.mark.parametrize("self_user", [False, True])
def test_accepted_user_deltas_replace_selected_aliases_and_clear_the_authenticated_identity(self_user: bool) -> None:
    async def scenario() -> None:
        peer = PeerCacheEntry(id=71, kind="self" if self_user else "user", access_hash=710, username="oldprimary", phone=OBSERVATION_OLD_PHONE, raw={"_miniproto_complete": True, "first_name":"Old", "last_name":"User", "usernames":["oldsecondary"]})
        account = UserIdentity(id=71 if self_user else 72, access_hash=710, first_name="Old", last_name="User", username="oldprimary", phone=OBSERVATION_OLD_PHONE)
        storage = InMemorySessionStorage(SessionRecord(user=account, peers=(peer,), update_state=UpdateState(pts=1)))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
        manager = client._update_manager
        accepted = types.UpdateUserName(user_id=71, first_name="New", last_name="", usernames=(types.Username(username="newprimary", active=True), types.Username(username="inactive", active=False), types.Username(username="newsecondary", active=True)))
        await manager.handle_raw_update(types.Updates(updates=(accepted,), users=(), chats=(), date=100, seq=1))
        record = session_record_from_mapping(await storage.load() or {})
        updated = record.peers[0]
        assert (updated.username, updated.phone, updated.access_hash) == ("newprimary", OBSERVATION_OLD_PHONE, 710)
        assert (updated.raw or {})["title"] == "New"
        assert set(updated.username_observed_at or {}) == {"newprimary", "newsecondary"}
        if self_user:
            assert record.user is not None
            assert (record.user.first_name, record.user.last_name, record.user.username) == ("New", None, "newprimary")
        else:
            assert record.user == account
        cleared = types.UpdateUserName(user_id=71, first_name="New", last_name="", usernames=())
        removed_phone = types.UpdateUserPhone(user_id=71, phone="")
        await manager.handle_raw_update(types.UpdatesDifference(new_messages=(), new_encrypted_messages=(), users=(), chats=(), other_updates=(cleared, removed_phone), state=types.UpdatesState(pts=2, qts=0, seq=2, date=101, unread_count=0)))
        await manager.handle_raw_update(types.Updates(updates=(accepted,), users=(), chats=(), date=102, seq=1))
        record = session_record_from_mapping(await storage.load() or {})
        assert record.peers[0].phone is None and record.peers[0].username is None
        assert record.peers[0].username_observed_at == {}
        assert record.peers[0].access_hash == 710
        if self_user:
            assert record.user is not None and record.user.username is None and record.user.phone is None
        else:
            assert record.user == account

    run(scenario())


def test_basic_group_revisions_refresh_unknown_or_gapped_chats_and_skip_duplicates() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10)
        full = types.ChatFull(id=55, about="group", participants=types.ChatParticipantsForbidden(chat_id=55), notify_settings=types.PeerNotifySettings())
        fresh = [types.MessagesChatFull(full_chat=full, chats=(types.Chat(id=55, title="group", photo=types.ChatPhotoEmpty(), date=100, participants_count=count, version=version),), users=()) for count, version in ((4, 10), (6, 14))]
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), list(fresh))
        manager = client._update_manager
        received: list[Update] = []
        manager.on(Update, received.append)
        initial = types.UpdateChatParticipantAdmin(chat_id=55, user_id=42, is_admin=True, version=10)
        joined = types.UpdateChatParticipantAdd(chat_id=55, user_id=43, inviter_id=42, date=102, version=11)
        gap = types.UpdateChatParticipantDelete(chat_id=55, user_id=45, version=14)
        snapshot = types.UpdateChatParticipants(participants=types.ChatParticipants(chat_id=55, participants=(types.ChatParticipant(user_id=42, inviter_id=1, date=70),), version=15))
        bot = types.UpdateChatParticipant(chat_id=55, actor_id=42, user_id=7, date=105, qts=1)
        for raw in (initial, joined, joined):
            await manager.handle_raw_update(raw)
        saved = session_record_from_mapping(await storage.load() or {})
        assert (saved.peers[0].raw or {})["participants_count"] == 5
        for raw in (gap, snapshot, snapshot, bot, bot):
            await manager.handle_raw_update(raw)
        assert [event.raw for event in received] == [joined, snapshot, bot]
        assert client.update_requests == [functions.MessagesGetFullChat(chat_id=55), functions.MessagesGetFullChat(chat_id=55)]
        saved = session_record_from_mapping(await storage.load() or {})
        assert saved.update_state.qts == 1
        info = saved.peers[0].raw or {}
        assert (info["version"], info["participants_count"], info["title"]) == (15, 1, "group")

    run(scenario())


@pytest.mark.parametrize("kind", ["user", "bot", "unknown"])
def test_gateway_reports_only_committed_eligible_messages_once_per_peer(monkeypatch: pytest.MonkeyPatch, kind: str) -> None:
    monkeypatch.setattr("miniproto.updates.manager.time.time", lambda: 100.9)

    class UnavailableStorage(InMemorySessionStorage):
        fail = True

        async def mutate(self, transform):
            if self.fail:
                self.fail = False
                raise OSError("write failed")
            return await super().mutate(transform)

    async def scenario() -> None:
        account = None if kind == "unknown" else UserIdentity(id=100, is_bot=kind == "bot")
        storage = UnavailableStorage(SessionRecord(user=account, update_state=UpdateState(pts=10)))
        manager = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))._update_manager
        reports: list[tuple[object, tuple[int, ...]]] = []
        manager.on_delivery_report = lambda peer, ids: reports.append((peer, ids))
        messages = tuple(types.Message(id=msg_id, peer_id=types.PeerUser(user_id=user_id), date=90, message="test", out=out, report_delivery_until_date=until) for msg_id, user_id, until, out in ((1, 42, 99, False), (2, 42, 100, False), (3, 42, 101, False), (4, 42, 93, True), (5, 42, 93, False), (6, 43, 99, False), (7, 42, None, False)))
        envelope = types.Updates(updates=tuple(types.UpdateNewMessage(message=message, pts=10 + message.id, pts_count=1) for message in messages), users=(), chats=(), seq=1, date=100)
        with pytest.raises(OSError, match="write failed"):
            await manager.handle_raw_update(envelope)
        assert not reports
        await manager.handle_raw_update(envelope)
        await manager.handle_raw_update(envelope)
        await manager.handle_raw_update(types.UpdatesDifference(new_messages=messages, new_encrypted_messages=(), other_updates=(), users=(), chats=(), state=types.UpdatesState(pts=17, qts=0, seq=1, date=100, unread_count=0)))
        if kind == "user":
            assert len(reports) == 2
            assert (types.PeerUser(user_id=42), (1, 5)) in reports
            assert (types.PeerUser(user_id=43), (6,)) in reports
        else:
            assert reports == []

    run(scenario())


def test_unbound_authorization_key_suppresses_idle_and_session_loss_recovery(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("miniproto.updates.manager._UPDATE_SILENCE_SECONDS", 0.01)

    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(auth_key=AuthKey(dc_id=2, key=AUTH_KEY), update_state=UpdateState(pts=5)))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
        async with client:
            manager = client._update_manager
            manager._request_difference()
            await asyncio.sleep(0.03)
            assert not manager._difference_needed and manager._raw_updates.empty()
            assert client.update_requests == []

    run(scenario())


def test_secondary_updates_are_saved_before_get_difference_acknowledges_them() -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=10, qts=5, seq=3, date=51)
        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)
        current = types.UpdateBotStopped(user_id=42, stopped=True, date=102, qts=6)
        unsequenced = types.UpdateChannel(channel_id=55)
        observed: list[tuple[int, int, int]] = []

        async def remote(request: object) -> object:
            assert isinstance(request, functions.UpdatesGetDifference)
            saved = session_record_from_mapping(await storage.load() or {})
            observed.append((request.qts, saved.update_state.qts, saved.update_state.seq))
            return types.UpdatesDifferenceEmpty(date=101, seq=4)

        manager = UpdateManager(config, storage, remote)
        delivered: list[Update] = []
        manager.on(Update, delivered.append)
        await manager.handle_raw_update(types.Updates(updates=(unsequenced, current), users=(), chats=(), date=102, seq=5))
        assert observed == [(6, 6, 3)]
        assert [event.raw for event in delivered] == [current, unsequenced]
        assert manager._current_cursor().seq == 5

    run(scenario())


def test_channel_counters_embedded_in_common_difference_recover_their_independent_stream() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(update_state=UpdateState(pts=10), peers=(PeerCacheEntry(kind="channel", id=123, access_hash=900),), metadata={"updates": {"channels":{"123":{"pts":4}}}}))
        current = types.UpdateNewChannelMessage(message=raw_channel_message(9, "channel", date=105), pts=7, pts_count=1)
        missing = raw_channel_message(8, "missing", date=104)
        channel = types.UpdatesChannelDifference(new_messages=(missing,), other_updates=(), chats=(), users=(), pts=6, final=True)
        common = types.UpdatesDifference(new_messages=(), new_encrypted_messages=(), other_updates=(current,), chats=(), users=(), state=types.UpdatesState(pts=11, qts=0, seq=2, date=105, unread_count=0))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [common, channel])
        received: list[Update] = []
        client.on(Update, received.append)
        await client._handle_raw_update(types.UpdatesTooLong())
        assert [event.raw for event in received] == [missing, current]
        assert len(client.update_requests) == 2
        query = client.update_requests[-1]
        assert isinstance(query, functions.UpdatesGetChannelDifference) and query.pts == 4
        cursor = client._update_manager._current_cursor()
        assert (cursor.pts, cursor.channel_cursor(123).pts) == (11, 7)

    run(scenario())


def test_partial_background_recovery_preserves_committed_events_and_restores_from_the_last_slice(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("miniproto.updates.manager._INITIAL_RECOVERY_RETRY_DELAY", 0.001)

    async def scenario() -> None:
        storage = storage_with_state(pts=10)
        before = types.UpdateChannel(channel_id=7)
        first = raw_message(8, "page one")
        second = raw_message(9, "page two")
        first_page = types.UpdatesDifferenceSlice(new_messages=(first,), new_encrypted_messages=(), other_updates=(), users=(), chats=(), intermediate_state=types.UpdatesState(pts=11, qts=0, seq=1, date=100, unread_count=0))
        last_page = types.UpdatesDifference(new_messages=(second,), new_encrypted_messages=(), other_updates=(), users=(), chats=(), state=types.UpdatesState(pts=12, qts=0, seq=2, date=101, unread_count=0))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [first_page, ConnectionError("disconnected"), last_page])
        manager = client._update_manager
        await manager.feed_raw_update(before)
        await manager.feed_raw_update(types.UpdatesTooLong())
        await manager.start()
        try:
            iterator = manager.iter_updates()
            events = [await asyncio.wait_for(anext(iterator), 1) for _ in range(3)]
            assert [event.raw for event in events] == [before, first, second]
            assert [request.pts for request in client.update_requests if isinstance(request, functions.UpdatesGetDifference)] == [10, 11, 11]
            assert manager._updates.empty() and manager._current_cursor().pts == 12
            await iterator.aclose()
        finally:
            await manager.stop()

    run(scenario())


@pytest.mark.parametrize("changed", ["account", "authorization", "logout"])
def test_competing_session_write_cannot_inherit_a_pending_difference(changed: str) -> None:
    async def scenario() -> None:
        account = UserIdentity(id=4)
        original_key = AuthKey(dc_id=2, key=AUTH_KEY)
        original = SessionRecord(user=account, auth_key=original_key, update_state=UpdateState(pts=10))
        if changed == "logout":
            replacement = SessionRecord()
        else:
            replacement = SessionRecord(user=UserIdentity(id=5) if changed == "account" else account, auth_key=AuthKey(dc_id=2, key=b"n" * 256) if changed == "authorization" else original_key, update_state=UpdateState(pts=70))
        storage = InMemorySessionStorage(original)
        config = ClientConfig(api_id=1, api_hash="offline", session_storage=storage)

        async def remote(request: object) -> object:
            assert isinstance(request, functions.UpdatesGetDifference) and request.pts == 10
            await storage.save(replacement)
            return types.UpdatesDifference(new_messages=(raw_message(1, "old"),), new_encrypted_messages=(), other_updates=(), users=(), chats=(), state=types.UpdatesState(pts=11, qts=0, seq=3, date=101, unread_count=0))

        manager = UpdateManager(config, storage, remote)
        delivered: list[Update] = []
        manager.on(Update, delivered.append)
        await manager.handle_raw_update(types.UpdatesTooLong())
        assert not delivered and manager._cursor is None
        assert session_record_from_mapping(await storage.load() or {}) == replacement

    run(scenario())


def test_unidentified_channel_message_cannot_advance_global_pts_and_service_messages_keep_their_timestamp() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(user=UserIdentity(id=100), update_state=UpdateState(pts=10)))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [types.UpdatesDifferenceEmpty(date=101, seq=0)])
        received: list[Update] = []
        client.on(Update, received.append)
        unknown = types.UpdateNewChannelMessage(message=types.MessageEmpty(id=4), pts=11, pts_count=1)
        await client._handle_raw_update(unknown)
        assert not received and client._update_manager._current_cursor().pts == 10
        assert len(client.update_requests) == 1 and isinstance(client.update_requests[0], functions.UpdatesGetDifference)
        service = types.UpdateNewMessage(message=types.MessageService(id=5, peer_id=types.PeerUser(user_id=42), date=103, action=types.MessageActionEmpty()), pts=11, pts_count=1)
        await client._handle_raw_update(service)
        assert len(received) == 1 and received[0].raw == service
        assert received[0].date == datetime.fromtimestamp(103, UTC)
        assert client._update_manager._current_cursor().pts == 11

    run(scenario())


def test_difference_orders_secondary_events_and_cannot_bridge_unrelated_mailboxes() -> None:
    async def scenario() -> None:
        storage = InMemorySessionStorage(SessionRecord(update_state=UpdateState(pts=10, qts=2), peers=(PeerCacheEntry(kind="channel", id=123, access_hash=900),), metadata={"updates": {"channels":{"123":{"pts":4}}}}))
        first = types.UpdateBotStopped(user_id=42, stopped=True, date=100, qts=3)
        second = types.UpdateBotStopped(user_id=42, stopped=False, date=100, qts=4)
        later = types.UpdateBotStopped(user_id=42, stopped=True, date=105, qts=7)
        gapped_read = types.UpdateDeleteMessages(messages=(7,), pts=13, pts_count=1)
        channel = types.UpdatesChannelDifference(new_messages=(), other_updates=(later, gapped_read), chats=(), users=(), pts=6, final=True)
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [channel])
        received: list[Update] = []
        client.on(Update, received.append)
        common = types.UpdatesDifference(new_messages=(), new_encrypted_messages=(), other_updates=(second, first), chats=(), users=(), state=types.UpdatesState(pts=10, qts=4, seq=2, date=101, unread_count=0))
        await client._handle_raw_update(common)
        await client._handle_raw_update(types.UpdateChannelTooLong(channel_id=123))
        widget = types.UpdateMessageWidgetData(peer=types.PeerChannel(channel_id=123), msg_id=10, pts=7, pts_count=1)
        await client._handle_raw_update(widget)
        assert [event.raw for event in received] == [first, second, widget]
        cursor = client._update_manager._current_cursor()
        assert (cursor.qts, cursor.pts, cursor.channel_cursor(123).pts) == (4, 10, 7)
        assert len(client.update_requests) == 1

    run(scenario())


@pytest.mark.parametrize("sqlite", [False, True])
def test_sparse_peer_observations_preserve_unrelated_records_and_export_detached_snapshots(tmp_path: Path, sqlite: bool) -> None:
    async def scenario() -> None:
        storage = EncryptedSQLiteSessionStorage(tmp_path / "sparse.sqlite", key=OBSERVATION_STORAGE_KEY) if sqlite else InMemorySessionStorage()
        account = UserIdentity(id=42, access_hash=42, first_name="Old")
        original = (PeerCacheEntry(kind="user", id=42, access_hash=42), PeerCacheEntry(kind="channel", id=42, access_hash=7, raw={"nested": ["retained"]}), PeerCacheEntry(kind="chat", id=42), PeerCacheEntry(kind="user", id=9, access_hash=19))
        await storage.save(SessionRecord(user=account, peers=original))
        state = types.UpdatesState(pts=20, qts=2, seq=3, date=100, unread_count=0)
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [state, state])
        manager = client._update_manager
        try:
            await manager.handle_raw_update(types.Updates(updates=(types.UpdateUserPhone(user_id=9, phone="123"),), users=(types.User(id=42, first_name="Actual"),), chats=(), seq=1, date=90))
            stored = session_record_from_mapping(await storage.load() or {})
            assert stored.user == UserIdentity(id=42, access_hash=42, first_name="Actual")
            by_key = {(peer.kind, peer.id): peer for peer in stored.peers}
            assert len(stored.peers) == len(by_key) == len(original)
            assert by_key["channel", 42] == original[1] and by_key["chat", 42] == original[2]
            assert by_key["self", 42].access_hash == 42 and by_key["user", 9].phone == "123"
            compact = await manager.sync_state(include_entities=False)
            exported = await manager.sync_state()
            assert compact.pts == exported.pts == 20 and compact.entities == ()
            assert tuple(entity.to_peer_cache_entry() for entity in exported.entities) == stored.peers
            channel = next(entity for entity in exported.entities if entity.kind == "channel")
            assert channel.raw is not None
            channel.raw["nested"].append("local edit")
            assert session_record_from_mapping(await storage.load() or {}).peers == stored.peers
        finally:
            await client._storage.close()

    run(scenario())


def test_short_messages_load_new_contacts_and_recheck_after_peer_replacement() -> None:
    async def scenario() -> None:
        contacts = tuple(PeerCacheEntry(kind="user", id=peer_id) for peer_id in (41, 42))
        account = UserIdentity(id=5)
        storage = InMemorySessionStorage(SessionRecord(user=account, peers=contacts, update_state=UpdateState(pts=10)))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [types.UpdatesDifferenceEmpty(date=101, seq=0)])
        manager = client._update_manager
        first = short_message(11, "first", user_id=41, pts=11)
        second = short_message(12, "second", user_id=42, pts=12)
        third = short_message(13, "recent", user_id=43, pts=13)
        envelope = types.Updates(updates=(), users=(types.User(id=43),), chats=(), seq=0, date=100)
        assert [event.raw for event in await manager._commit_updates((first, second, envelope, third))] == [first, second, third]
        await manager.handle_raw_update(short_message(14, "known", user_id=42, pts=14))
        assert not client.update_requests
        await client._storage.save(SessionRecord(user=account, peers=contacts[:1], update_state=UpdateState(pts=14)))
        await manager.handle_raw_update(short_message(15, "missing", user_id=42, pts=15))
        assert len(client.update_requests) == 1
        request = client.update_requests[0]
        assert isinstance(request, functions.UpdatesGetDifference) and request.pts == 14

    run(scenario())


@pytest.mark.parametrize("source_kind", ["user", "channel"])
def test_minimal_channel_recovery_reads_durable_message_source_by_identity(source_kind: Literal["user", "channel"]) -> None:
    async def scenario() -> None:
        peers = (PeerCacheEntry(kind="user", id=42, access_hash=55), PeerCacheEntry(kind="channel", id=42, access_hash=66), PeerCacheEntry(kind="channel", id=123, raw={"_miniproto_from_message": [source_kind, 42, 8]}))
        storage = InMemorySessionStorage(SessionRecord(user=UserIdentity(id=99), peers=peers))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage), [types.UpdatesChannelDifferenceEmpty(final=True, pts=19)])
        await client._handle_raw_update(types.UpdateChannelTooLong(channel_id=123, pts=18))
        assert len(client.update_requests) == 1
        query = client.update_requests[0]
        source = types.InputPeerUser(user_id=42, access_hash=55) if source_kind == "user" else types.InputPeerChannel(channel_id=42, access_hash=66)
        assert isinstance(query, functions.UpdatesGetChannelDifference)
        assert query.channel == types.InputChannelFromMessage(peer=source, msg_id=8, channel_id=123)
        assert session_record_from_mapping(await storage.load() or {}).peers == peers

    run(scenario())


def test_channel_counter_batch_rolls_back_together_and_preserves_unrelated_stored_channels() -> None:
    class FailingStorage(InMemorySessionStorage):
        fail = True

        async def mutate(self, transform):
            if self.fail:
                self.fail = False
                transform(await self.load())
                raise OSError("transaction interrupted")
            return await super().mutate(transform)

    async def scenario() -> None:
        original = {"1": {"pts": 10}, "2": {"pts": 20}, "3": {"pts": 30}}
        storage = FailingStorage(SessionRecord(metadata={"updates": {"channels": original}}))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
        manager = client._update_manager
        batch = tuple(types.UpdateNewChannelMessage(message=raw_channel_message(pts, "channel", channel_id=channel), pts=pts, pts_count=1) for channel, pts in ((1, 12), (2, 21), (1, 11), (4, 41)))
        envelope = types.Updates(updates=batch, users=(), chats=(), seq=1, date=150)
        delivered: list[Update] = []
        manager.on(Update, delivered.append)
        with pytest.raises(OSError, match="transaction interrupted"):
            await manager.handle_raw_update(envelope)
        assert not delivered and not client.update_requests
        assert [(entry.channel_id, entry.pts) for entry in manager._current_cursor().channel_cursors] == [(1, 10), (2, 20), (3, 30)]
        independent = {"pts": 31, "date": datetime.fromtimestamp(151, UTC).isoformat()}
        await client._storage.save(SessionRecord(metadata={"updates": {"channels": {**original, "3": independent}}}))
        await manager.handle_raw_update(envelope)
        assert [event.raw for event in delivered] == [batch[2], batch[1], batch[0], batch[3]]
        assert not client.update_requests
        stored = session_record_from_mapping(await storage.load() or {})
        assert stored.update_state.seq == 1
        channels = stored.metadata["updates"]["channels"]
        assert {key: value["pts"] for key, value in channels.items()} == {"1": 12, "2": 21, "3": 31, "4": 41}
        assert channels["3"] == independent
        assert channels["1"]["date"] == datetime.fromtimestamp(150, UTC).isoformat()

    run(scenario())


@pytest.mark.parametrize("fail_first", [False, True])
def test_rpc_snapshot_observes_peers_once_and_falls_back_after_a_failed_commit(fail_first: bool) -> None:
    class SnapshotStorage(InMemorySessionStorage):
        writes = 0

        async def mutate(self, transform):
            if fail_first and not self.writes:
                self.writes += 1
                raise OSError("failed initial snapshot")
            self.writes += 1
            return await super().mutate(transform)

    async def scenario() -> None:
        storage = SnapshotStorage(SessionRecord(update_state=UpdateState(pts=5)))
        client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
        request = functions.ChannelsGetMessages(channel=types.InputChannel(channel_id=123, access_hash=900), id=())
        for pts in (40, 50, 60):
            result = types.MessagesChannelMessages(pts=pts, count=0, messages=(), users=(types.User(id=42, access_hash=pts),), chats=(), topics=())
            await client._observe_rpc_result(request, result, client._session_generation)
            stored = session_record_from_mapping(await storage.load() or {})
            assert len(stored.peers) == 1 and stored.peers[0].access_hash == pts
        assert stored.metadata["updates"]["channels"]["123"]["pts"] == (50 if fail_first else 40)
        assert storage.writes == 3 + int(fail_first)

    run(scenario())


def test_business_connections_publish_after_commit_in_qts_order_during_live_and_recovered_updates() -> None:
    class FailingStorage(InMemorySessionStorage):
        fail = True

        async def mutate(self, transform):
            if self.fail:
                self.fail = False
                raise OSError("connection not saved")
            return await super().mutate(transform)

    async def scenario() -> None:
        storage = FailingStorage(SessionRecord(user=UserIdentity(id=1, is_bot=True), update_state=UpdateState(pts=10)))
        client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
        manager = client._update_manager
        changes: list[object] = []
        manager.on_business_connection = changes.append
        connections = tuple(types.BotBusinessConnection(connection_id="example", user_id=9, dc_id=i, date=100+i, disabled=i == 3) for i in (1, 2, 3))
        first, second, third = (types.UpdateBotBusinessConnect(connection=connection, qts=i) for i, connection in enumerate(connections, 1))
        with pytest.raises(OSError, match="connection not saved"):
            await manager.handle_raw_update(first)
        assert not changes
        await manager.handle_raw_update(first)
        await manager.handle_raw_update(first)
        assert changes == [connections[0]]
        client.responses.append(types.UpdatesDifference(new_messages=(), new_encrypted_messages=(), other_updates=(third, first, second), users=(), chats=(), state=types.UpdatesState(pts=10, qts=3, seq=1, date=103, unread_count=0)))
        await manager.handle_raw_update(types.UpdatesTooLong())
        assert changes == list(connections)
        assert session_record_from_mapping(await storage.load() or {}).update_state.qts == 3

    run(scenario())


@pytest.mark.parametrize("channel", [False, True])
def test_single_message_envelopes_match_combined_counters_and_delivery_receipts(channel: bool) -> None:
    async def scenario() -> None:
        initial = SessionRecord(user=UserIdentity(id=55), update_state=UpdateState(pts=10, seq=4, date=datetime.fromtimestamp(80, UTC)), metadata={"updates": {"channels": {"123": {"pts": 10, "date": datetime.fromtimestamp(80, UTC).isoformat()}}}})
        peer = types.PeerChannel(channel_id=123) if channel else types.PeerUser(user_id=42)
        constructor = types.UpdateNewChannelMessage if channel else types.UpdateNewMessage
        payloads = []
        for message_id, pts, count, seq in ((11, 12, 2, 5), (11, 13, 1, 6), (12, 14, 1, 0), (13, 15, 1, 5), (14, 15, 0, 7)):
            message = types.Message(id=message_id, peer_id=peer, date=100 + pts, message="test", entities=(types.MessageEntityBold(offset=0, length=4),), report_delivery_until_date=1)
            payloads.append((constructor(message=message, pts=pts, pts_count=count), seq, 200 + pts))
        snapshots = []
        for combined in (True, False):
            storage = InMemorySessionStorage(initial)
            client = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
            manager = client._update_manager
            reports: list[tuple[object, tuple[int, ...]]] = []
            manager.on_delivery_report = lambda destination, ids, output=reports: output.append((destination, ids))
            envelopes: list[object] = [types.UpdatesCombined(updates=(update,), users=(), chats=(), seq_start=seq, seq=seq, date=date) if combined else types.Updates(updates=(update,), users=(), chats=(), seq=seq, date=date) for update, seq, date in payloads]
            events = await manager._commit_updates(envelopes)
            assert not client.update_requests
            assert [event.message.id for event in events if isinstance(event, NewMessage) and event.message] == [11, 12, 13, 14]
            assert reports == [(peer, (11, 12, 13, 14))]
            snapshots.append((events, await storage.load()))
        assert snapshots[0] == snapshots[1]

    run(scenario())


@pytest.mark.parametrize("wrapper", ["payment", "invite", "join"])
def test_wrapped_rpc_updates_cannot_reapply_rejected_peer_vectors(wrapper: str) -> None:
    async def scenario() -> None:
        storage = storage_with_state(pts=7, seq=2)
        client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))
        for seq, access_hash in ((3, 900), (2, 100)):
            updates = types.Updates(updates=(), users=(types.User(id=42, access_hash=access_hash),), chats=(), seq=seq, date=100 + seq)
            if wrapper == "payment":
                result = types.PaymentsPaymentResult(updates=updates)
            elif wrapper == "invite":
                result = types.MessagesInvitedUsers(updates=updates, missing_invitees=())
            else:
                result = types.MessagesChatInviteJoinResultOk(updates=updates)
            await client._observe_rpc_result(object(), result, client._session_generation)
        saved = session_record_from_mapping(await storage.load() or {})
        assert saved.update_state.seq == 3 and len(saved.peers) == 1
        assert saved.peers[0].access_hash == 900

    run(scenario())


@pytest.mark.parametrize("fail", [False, True])
def test_internal_channel_probe_commits_its_peer_with_the_recovery_cursor(monkeypatch: pytest.MonkeyPatch, fail: bool) -> None:
    async def scenario() -> None:
        original = SessionRecord(peers=(PeerCacheEntry(kind="channel", id=123, access_hash=70),))
        storage = InMemorySessionStorage(original)
        client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))

        async def remote(request: object, **kwargs: object) -> object:
            if isinstance(request, functions.ChannelsGetFullChannel):
                return channel_info(123, 80)
            assert isinstance(request, functions.UpdatesGetChannelDifference) and request.pts == 80
            assert session_record_from_mapping(await storage.load() or {}) == original
            if fail:
                raise OSError("channel unavailable")
            return types.UpdatesChannelDifferenceEmpty(final=True, pts=81)

        monkeypatch.setattr(client, "_invoke_via_sender", remote)
        trigger = types.UpdateChannelTooLong(channel_id=123)
        if fail:
            with pytest.raises(OSError, match="channel unavailable"):
                await asyncio.wait_for(client._handle_raw_update(trigger), 1)
            assert session_record_from_mapping(await storage.load() or {}) == original
        else:
            await asyncio.wait_for(client._handle_raw_update(trigger), 1)
            saved = session_record_from_mapping(await storage.load() or {})
            assert saved.peers[0].access_hash == 900
            assert saved.metadata["updates"]["channels"]["123"]["pts"] == 81

    run(scenario())


def test_raw_event_hook_observes_committed_live_recovered_and_rpc_payloads_once() -> None:
    class FailingStorage(InMemorySessionStorage):
        fail = True

        async def mutate(self, transform):
            if self.fail:
                self.fail = False
                raise OSError("transaction interrupted")
            return await super().mutate(transform)

    async def scenario() -> None:
        storage = FailingStorage(SessionRecord(update_state=UpdateState(pts=10)))
        manager = FakeUpdateClient(ClientConfig(api_id=1, api_hash="offline", session_storage=storage))._update_manager
        live = types.UpdateNewMessage(message=raw_message(11, "live"), pts=11, pts_count=1)
        recovered = raw_message(12, "recovered")
        edit = types.UpdateEditMessage(message=raw_message(12, "edited"), pts=13, pts_count=1)
        observed: list[tuple[str, object]] = []
        complete = asyncio.Event()

        def hook(raw: object) -> None:
            observed.append(("hook", raw))
            if raw is live:
                raise RuntimeError("an observer cannot block public delivery")

        def handler(event: Update) -> None:
            observed.append(("handler", event.raw))
            if event.raw is edit:
                complete.set()

        manager.on_raw_update = hook
        manager.on(Update, handler)
        with pytest.raises(OSError):
            await manager.handle_raw_update(live)
        assert not observed
        await manager.handle_raw_update(live)
        await manager.handle_raw_update(live)
        await manager.handle_raw_update(types.UpdatesDifference(new_messages=(live.message, recovered), new_encrypted_messages=(), other_updates=(), users=(), chats=(), state=types.UpdatesState(pts=12, qts=0, seq=0, date=101, unread_count=0)))
        await manager.start()
        try:
            await manager._feed_rpc_result(object(), types.Updates(updates=(edit,), users=(), chats=(), date=102, seq=1))
            await asyncio.wait_for(complete.wait(), 1)
        finally:
            await manager.stop()
        assert observed == [(phase, raw) for raw in (live, recovered, edit) for phase in ("hook", "handler")]
        assert session_record_from_mapping(await storage.load() or {}).update_state.pts == 13

    run(scenario())
