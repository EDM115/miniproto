from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime

import pytest

import miniproto.messages as messages
from miniproto import (
    AuthKey,
    Client,
    ClientConfig,
    DCOption,
    InMemorySessionStorage,
    Message,
    Peer,
    SessionRecord,
    encode_file_id,
    event_loop,
)
from miniproto.errors import FloodWait
from miniproto.messages import message_from_update_result
from miniproto.mtproto.codec import RpcErrorBody, encode_message_body
from miniproto.raw import functions, types
from miniproto.session.models import PeerCacheEntry, UserIdentity, session_record_from_mapping

AUTH_KEY = b"m" * 256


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
        request = inner_request(body)
        if isinstance(request, functions.UpdatesGetState):
            return types.UpdatesState(pts=1, qts=0, date=100, seq=0, unread_count=0)
        if isinstance(request, functions.UpdatesGetDifference):
            return types.UpdatesDifferenceEmpty(date=request.date, seq=0)
        self.requests.append(body)
        if not self.responses:
            raise AssertionError("fake sender has no queued response")
        return self.responses.pop(0)

    async def disconnect(self) -> None:
        self.is_connected = False


def run(coro):
    return event_loop.run(coro)


def storage_with_auth(
    *, peers: tuple[PeerCacheEntry, ...] = (), user: UserIdentity | None = None
) -> InMemorySessionStorage:
    return InMemorySessionStorage(
        SessionRecord(
            dc_id=2,
            auth_key=AuthKey(dc_id=2, key=AUTH_KEY, key_id=123),
            dc_options=(DCOption(id=2, ip_address="127.0.0.1", port=443),),
            user=user,
            peers=peers,
        )
    )


def inner_request(wrapped: object) -> object:
    if isinstance(wrapped, functions.InvokeWithoutUpdates):
        wrapped = wrapped.query
    if isinstance(wrapped, functions.InvokeWithLayer):
        assert isinstance(wrapped.query, functions.InitConnection)
        return wrapped.query.query
    return wrapped


def rpc_error(code: int, text: str) -> bytes:
    return encode_message_body(RpcErrorBody(error_code=code, error_message=text))


def test_send_message_uses_cached_input_peer_and_generated_send_request() -> None:
    async def scenario() -> None:
        storage = storage_with_auth(peers=(PeerCacheEntry(id=7, kind="user", access_hash=77, username="alice"),))
        sender = FakeSender([types.UpdateShortSentMessage(id=123, pts=1, pts_count=1, date=1_700_000_000)])
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender = sender
        await client.connect()
        message = await client.send_message("@alice", "hello")
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.MessagesSendMessage)
        assert isinstance(request.peer, types.InputPeerUser)
        assert request.peer.user_id == 7
        assert request.peer.access_hash == 77
        assert request.message == "hello"
        assert request.entities is None
        assert request.random_id > 0
        assert message.id == 123
        assert message.peer == Peer(id=7, kind="user", access_hash=77)
        assert message.text == "hello"

    run(scenario())


def test_send_message_parses_markdown_lite_entities() -> None:
    async def scenario() -> None:
        storage = storage_with_auth(user=UserIdentity(id=42, access_hash=9900, username="alice"))
        sender = FakeSender([types.UpdateShortSentMessage(id=124, pts=1, pts_count=1, date=1_700_000_000)])
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender = sender
        await client.connect()
        message = await client.send_message("me", "hi **bold** and `x`", parse_mode="markdown-lite", random_id=99)
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.MessagesSendMessage)
        assert isinstance(request.peer, types.InputPeerSelf)
        assert request.message == "hi bold and x"
        assert request.random_id == 99
        assert request.entities == (
            types.MessageEntityBold(offset=3, length=4),
            types.MessageEntityCode(offset=12, length=1),
        )
        assert message.entities == request.entities

    run(scenario())


def test_send_message_plain_text_keeps_markdown_markers_without_parse_mode() -> None:
    async def scenario() -> None:
        storage = storage_with_auth(user=UserIdentity(id=42, access_hash=9900, username="alice"))
        sender = FakeSender([types.UpdateShortSentMessage(id=125, pts=1, pts_count=1, date=1_700_000_000)])
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender = sender
        await client.connect()
        await client.send_message("self", "**not parsed**")
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.MessagesSendMessage)
        assert request.message == "**not parsed**"
        assert request.entities is None

    run(scenario())


def test_send_message_normalizes_message_from_updates_container_and_remembers_entities() -> None:
    async def scenario() -> None:
        storage = storage_with_auth(peers=(PeerCacheEntry(id=7, kind="user", access_hash=77, username="alice"),))
        raw_message = types.Message(id=77, peer_id=types.PeerUser(user_id=7), date=1_700_000_001, message="server text")
        sender = FakeSender(
            [
                types.Updates(
                    updates=(types.UpdateNewMessage(message=raw_message, pts=2, pts_count=1),),
                    users=(types.User(id=7, access_hash=70, username="alice2"),),
                    chats=(),
                    date=1_700_000_001,
                    seq=1,
                )
            ]
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender = sender
        await client.connect()
        message = await client.send_message(Peer(id=7, kind="user", access_hash=77), "client text")
        assert message.id == 77
        assert message.text == "server text"
        assert message.peer == Peer(id=7, kind="user", access_hash=77)
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.peers[0].username == "alice2"
        assert record.peers[0].access_hash == 70

    run(scenario())


def test_send_message_surfaces_flood_wait_errors_from_raw_invoke() -> None:
    async def scenario() -> None:
        storage = storage_with_auth(user=UserIdentity(id=42, access_hash=9900, username="alice"))
        sender = FakeSender([rpc_error(420, "FLOOD_WAIT_5")])
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender = sender
        await client.connect()
        with pytest.raises(FloodWait) as exc_info:
            await client.send_message("me", "hello")
        assert exc_info.value.seconds == 5

    run(scenario())


def test_get_history_returns_normalized_messages_and_remembers_entities() -> None:
    async def scenario() -> None:
        storage = storage_with_auth(peers=(PeerCacheEntry(id=7, kind="user", access_hash=77, username="alice"),))
        raw_message = types.Message(
            id=77, peer_id=types.PeerUser(user_id=7), date=1_700_000_001, message="history text"
        )
        sender = FakeSender(
            [
                types.MessagesMessages(
                    messages=(raw_message,),
                    chats=(),
                    users=(types.User(id=7, access_hash=99, username="alice2"),),
                    topics=(),
                )
            ]
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender = sender
        await client.connect()
        messages = await client.get_history("@alice", limit=10, offset_id=5)
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.MessagesGetHistory)
        assert isinstance(request.peer, types.InputPeerUser)
        assert request.limit == 10
        assert request.offset_id == 5
        assert messages == (
            Message(
                id=77,
                peer=Peer(id=7, kind="user", access_hash=77),
                text="history text",
                date=datetime.fromtimestamp(1_700_000_001, UTC),
                raw=raw_message,
            ),
        )
        loaded = await storage.load()
        assert loaded is not None
        record = session_record_from_mapping(loaded)
        assert record.peers[0].username == "alice2"
        assert record.peers[0].access_hash == 99

    run(scenario())


def test_history_preserves_negative_offsets_and_signed_hash_on_not_modified() -> None:
    async def scenario() -> None:
        peer = Peer(id=7, kind="user", access_hash=77)
        sender = FakeSender([types.MessagesMessagesNotModified(count=34)])
        client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=storage_with_auth()))
        client._sender = sender
        async with client:
            result = await client.get_history(
                peer, limit=0, offset_id=12, offset_date=100, add_offset=-5, max_id=22, min_id=7, hash=-23
            )
        assert result == ()
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.MessagesGetHistory)
        assert functions.MessagesGetHistory.deserialize(request.serialize()) == functions.MessagesGetHistory(
            peer=types.InputPeerUser(user_id=7, access_hash=77),
            limit=0,
            offset_id=12,
            offset_date=100,
            add_offset=-5,
            max_id=22,
            min_id=7,
            hash=-23,
        )

    run(scenario())


def test_edit_message_sends_generated_edit_request_and_normalizes_result() -> None:
    async def scenario() -> None:
        storage = storage_with_auth(peers=(PeerCacheEntry(id=7, kind="user", access_hash=77, username="alice"),))
        raw_message = types.Message(
            id=77,
            peer_id=types.PeerUser(user_id=7),
            date=1_700_000_002,
            message="edited bold",
            entities=(types.MessageEntityBold(offset=7, length=4),),
        )
        sender = FakeSender(
            [
                types.Updates(
                    updates=(types.UpdateEditMessage(message=raw_message, pts=2, pts_count=1),),
                    users=(),
                    chats=(),
                    date=1_700_000_002,
                    seq=1,
                )
            ]
        )
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender = sender
        await client.connect()
        message = await client.edit_message(
            "@alice",
            77,
            "edited **bold**",
            parse_mode="md",
            no_webpage=True,
            invert_media=True,
            schedule_date=1_700_000_100,
            quick_reply_shortcut_id=9,
        )
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.MessagesEditMessage)
        assert request.id == 77
        assert request.message == "edited bold"
        assert request.no_webpage and request.invert_media
        assert request.schedule_date == 1_700_000_100 and request.quick_reply_shortcut_id == 9
        assert request.entities == (types.MessageEntityBold(offset=7, length=4),)
        assert message.id == 77
        assert message.text == "edited bold"
        assert message.entities == request.entities

    run(scenario())


def test_markup_only_edit_omits_text_while_an_empty_caption_stays_explicit() -> None:
    async def scenario() -> None:
        peer = Peer(id=7, kind="user", access_hash=77)
        markup = types.ReplyInlineMarkup(rows=())
        raw = types.Message(id=14, peer_id=types.PeerUser(user_id=7), message="unchanged", date=100)
        server = types.Updates(
            updates=(types.UpdateEditMessage(message=raw, pts=2, pts_count=1),),
            users=(types.User(id=7, access_hash=77),),
            chats=(),
            date=100,
            seq=1,
        )
        sender = FakeSender([server, types.Updates(updates=(), users=(), chats=(), date=100, seq=0)])
        client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=storage_with_auth()))
        client._sender = sender
        async with client:
            retained = await client.edit_message(peer, 14, reply_markup=markup)
            cleared = await client.edit_message(peer, 14, "", reply_markup=markup)
        assert retained.text == "unchanged" and retained.raw is raw
        assert cleared.id == 14 and cleared.text == ""
        for request, expected in zip(sender.requests, (None, ""), strict=True):
            edit = inner_request(request)
            assert isinstance(edit, functions.MessagesEditMessage)
            decoded = functions.MessagesEditMessage.deserialize(edit.serialize())
            assert decoded.reply_markup == markup
            assert decoded.message == expected and decoded.entities is None

    run(scenario())


@pytest.mark.parametrize("update_type", [types.UpdateEditMessage, types.UpdateEditChannelMessage])
def test_message_normalization_unwraps_edit_inside_update_short(
    update_type: type[types.UpdateEditMessage] | type[types.UpdateEditChannelMessage],
) -> None:
    raw_message = types.Message(id=77, peer_id=types.PeerUser(user_id=7), date=1_700_000_002, message="edited")
    result = types.UpdateShort(update=update_type(message=raw_message, pts=2, pts_count=1), date=1_700_000_002)

    message = message_from_update_result(result, fallback_peer=Peer(id=7, kind="user"), fallback_text="fallback")

    assert message.id == 77
    assert message.text == "edited"


def test_delete_messages_uses_messages_delete_for_non_channels() -> None:
    async def scenario() -> None:
        storage = storage_with_auth(peers=(PeerCacheEntry(id=7, kind="user", access_hash=77, username="alice"),))
        sender = FakeSender([types.MessagesAffectedMessages(pts=2, pts_count=2)])
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender = sender
        await client.connect()
        result = await client.delete_messages("@alice", [77, 78], revoke=False)
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.MessagesDeleteMessages)
        assert request.revoke is False
        assert request.id == (77, 78)
        assert isinstance(result, types.MessagesAffectedMessages)
        assert result.pts_count == 2

    run(scenario())


def test_delete_messages_uses_channels_delete_for_channels() -> None:
    async def scenario() -> None:
        storage = storage_with_auth(peers=(PeerCacheEntry(id=8, kind="channel", access_hash=88, username="channel"),))
        sender = FakeSender([types.MessagesAffectedMessages(pts=3, pts_count=1)])
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        client._sender = sender
        await client.connect()
        await client.delete_messages("@channel", 99)
        request = inner_request(sender.requests[0])
        assert isinstance(request, functions.ChannelsDeleteMessages)
        assert isinstance(request.channel, types.InputChannel)
        assert request.channel.channel_id == 8
        assert request.channel.access_hash == 88
        assert request.id == (99,)

    run(scenario())


def test_send_message_rejects_unknown_parse_mode_and_options() -> None:
    async def scenario() -> None:
        storage = storage_with_auth(user=UserIdentity(id=42, access_hash=9900, username="alice"))
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=storage))
        with pytest.raises(ValueError, match="parse mode"):
            await client.send_message("me", "hello", parse_mode="html")
        with pytest.raises(TypeError, match="unsupported send_message options"):
            await client.send_message("me", "hello", unsupported=True)

    run(scenario())


@pytest.mark.parametrize("random_id", [0, True, 1 << 63, -(1 << 63) - 1])
def test_invalid_random_ids_fail_before_peer_lookup_or_file_upload(random_id: int) -> None:
    client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=InMemorySessionStorage()))
    with pytest.raises(ValueError, match="random_id"):
        run(client.send_message("@unresolved", "text", random_id=random_id))
    with pytest.raises(ValueError, match="random_id"):
        run(client.send_file("@unresolved", b"unuploaded", random_id=random_id))


def test_scheduled_sends_and_edits_preserve_repeat_rich_message_and_reply_fields() -> None:
    async def scenario() -> None:
        peer = Peer(id=7, kind="user", access_hash=77)
        sender = FakeSender([types.Updates(updates=(), users=(), chats=(), date=100, seq=0)] * 3)
        client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=storage_with_auth()))
        client._sender = sender
        reply = types.InputReplyToMessage(
            reply_to_msg_id=15,
            quote_text="🦊",
            quote_offset=3,
            quote_entities=(types.MessageEntityBold(offset=0, length=2),),
        )
        rich = types.InputRichMessageMarkdown(markdown="**title**")
        scheduled = 1_900_000_000
        repeat = 86_400
        location = types.InputDocumentFileLocation(id=17, access_hash=37, file_reference=b"offline", thumb_size="")
        async with client:
            await client.send_message(
                peer,
                "title",
                random_id=-(1 << 63),
                clear_draft=True,
                reply_to=reply,
                schedule_date=scheduled,
                schedule_repeat_period=repeat,
                rich_message=rich,
            )
            await client.send_file(
                peer,
                encode_file_id(location),
                random_id=(1 << 63) - 1,
                caption="title",
                clear_draft=True,
                reply_to=reply,
                schedule_date=scheduled,
                schedule_repeat_period=repeat,
            )
            await client.edit_message(
                peer, 81, "title", schedule_date=scheduled, schedule_repeat_period=repeat, rich_message=rich
            )

        send, media, edit = (inner_request(request) for request in sender.requests)
        assert isinstance(send, functions.MessagesSendMessage)
        assert isinstance(media, functions.MessagesSendMedia)
        assert isinstance(edit, functions.MessagesEditMessage)
        assert send.random_id == -(1 << 63) and media.random_id == (1 << 63) - 1
        assert send.clear_draft and media.clear_draft
        assert send.reply_to == media.reply_to == reply
        assert send.rich_message == edit.rich_message == rich
        for request in (send, media, edit):
            assert request.schedule_date == scheduled
            assert request.schedule_repeat_period == repeat
            assert type(request).deserialize(request.serialize()) == request

    run(scenario())


def test_draft_wire_format_preserves_quoted_topic_reply_and_explicit_clear() -> None:
    peer = types.InputPeerChannel(channel_id=34, access_hash=99)
    parsed = messages.parse_message_text("**🦊 \n**", "md")
    reply = types.InputReplyToMessage(
        reply_to_msg_id=90, top_msg_id=55, quote_text=parsed.text, quote_offset=2, quote_entities=parsed.entities
    )
    draft = functions.MessagesSaveDraft(peer=peer, reply_to=reply, message=parsed.text, entities=parsed.entities)
    restored = functions.MessagesSaveDraft.deserialize(draft.serialize())
    assert restored.reply_to == reply
    assert restored.message == "🦊 \n"
    assert restored.entities == (types.MessageEntityBold(offset=0, length=2),)
    clear = functions.MessagesSaveDraft(peer=peer, message="")
    restored = functions.MessagesSaveDraft.deserialize(clear.serialize())
    assert restored.message == "" and restored.reply_to is None and restored.entities is None


@pytest.mark.parametrize("parse_mode", ["markdown", "markdown-lite", "md", " MARKDOWN_LITE "])
def test_markdown_offsets_count_rendered_utf16_units(parse_mode: str) -> None:
    parsed = messages.parse_message_text("A😀\\* **é🦊**__e\u0301__`λ🚀` ```py\nZ🐈```!", parse_mode)

    assert parsed.text == "A😀* é🦊e\u0301λ🚀 py\nZ🐈!"
    assert parsed.entities == (
        types.MessageEntityBold(offset=5, length=3),
        types.MessageEntityItalic(offset=8, length=2),
        types.MessageEntityCode(offset=10, length=3),
        types.MessageEntityPre(offset=14, length=6, language=""),
    )


def test_trailing_whitespace_counts_towards_following_offsets_but_not_entity_lengths() -> None:
    parsed = messages.parse_message_text("😀** a🦊 \t**__ \n__`b\u2003` ```c\r\n```__e\u0301__", "md")

    assert parsed.text == "😀 a🦊 \t \nb\u2003 c\r\ne\u0301"
    assert parsed.entities == (
        types.MessageEntityBold(offset=2, length=4),
        types.MessageEntityCode(offset=10, length=1),
        types.MessageEntityPre(offset=13, length=1, language=""),
        types.MessageEntityItalic(offset=16, length=2),
    )


def test_empty_spans_do_not_advance_offsets_or_create_entities() -> None:
    parsed = messages.parse_message_text("😀****____``**q**``````__x__", "md")

    assert parsed.text == "😀qx"
    assert parsed.entities == (types.MessageEntityBold(offset=2, length=1), types.MessageEntityItalic(offset=3, length=1))  # fmt: skip


def test_span_contents_preserve_nested_markers_and_backslashes() -> None:
    parsed = messages.parse_message_text("**a__β__\\*🦊**__b`c`__", "md")

    assert parsed.text == "a__β__\\*🦊b`c`"
    assert parsed.entities == (types.MessageEntityBold(offset=0, length=10), types.MessageEntityItalic(offset=10, length=4))  # fmt: skip


def test_backslash_inside_span_does_not_escape_closing_delimiter() -> None:
    parsed = messages.parse_message_text("**x\\**tail", "md")

    assert parsed.text == "x\\tail"
    assert parsed.entities == (types.MessageEntityBold(offset=0, length=2),)


def test_escaped_astral_character_counts_as_two_utf16_units() -> None:
    parsed = messages.parse_message_text("\\🦊**x**", "md")

    assert parsed.text == "🦊x"
    assert parsed.entities == (types.MessageEntityBold(offset=2, length=1),)


def test_unmatched_delimiters_and_trailing_escape_remain_in_offsets() -> None:
    parsed = messages.parse_message_text("😀***x __q__ \\", "md")

    assert parsed.text == "😀***x q \\"
    assert parsed.entities == (types.MessageEntityItalic(offset=7, length=1),)


def test_unmatched_triple_backticks_remain_literal() -> None:
    parsed = messages.parse_message_text("```open", "md")

    assert parsed.text == "```open"
    assert parsed.entities == ()


def test_unsupported_triple_asterisks_remain_literal() -> None:
    parsed = messages.parse_message_text("***bold*** and __ok__", "md")
    assert parsed.text == "***bold*** and ok"
    assert parsed.entities == (types.MessageEntityItalic(offset=15, length=2),)


@pytest.mark.parametrize("with_message", [False, True])
def test_scheduled_send_correlates_random_id_and_message_box(with_message: bool) -> None:
    async def scenario() -> None:
        peer = Peer(id=7, kind="user", access_hash=77)
        scheduled = types.Message(id=12, peer_id=types.PeerUser(user_id=7), message="scheduled", date=200)
        updates: list[object] = [
            types.UpdateMessageID(id=11, random_id=8),
            types.UpdateMessageID(id=12, random_id=9),
            types.UpdateNewMessage(
                message=types.Message(id=11, peer_id=types.PeerUser(user_id=7), message="unrelated", date=100),
                pts=1,
                pts_count=1,
            ),
            types.UpdateNewScheduledMessage(
                message=types.Message(id=12, peer_id=types.PeerChannel(channel_id=7), message="other box", date=100)
            ),
        ]
        if with_message:
            updates.append(types.UpdateNewScheduledMessage(message=scheduled))
        sender = FakeSender([types.Updates(updates=tuple(updates), chats=(), users=(), date=100, seq=0)])
        client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=storage_with_auth()))
        client._sender = sender
        async with client:
            result = await client.send_message(peer, "from request", random_id=9, schedule_date=200)
        assert result.id == 12 and result.peer == peer
        assert result.text == ("scheduled" if with_message else "from request")

    run(scenario())


@pytest.mark.parametrize(
    "operation", ["send", "edit", "schedule", "reschedule", "new-shortcut", "shortcut", "edit-shortcut"]
)
def test_send_and_edit_match_the_correct_message_sequence_for_the_same_peer(operation: str) -> None:
    async def scenario() -> None:
        peer = Peer(id=7, kind="self", access_hash=77)
        raw_peer = types.PeerUser(user_id=7)
        sent = types.Message(id=14, peer_id=raw_peer, message="sent", date=120, out=True)
        edited = types.Message(id=14, peer_id=raw_peer, message="edited", date=110, out=True)
        queued = types.Message(id=14, peer_id=raw_peer, message="queued", date=200, out=True)
        shortcut = types.Message(id=14, peer_id=raw_peer, message="shortcut", date=100, quick_reply_shortcut_id=42)
        updates = (
            types.UpdateEditMessage(message=edited, pts=2, pts_count=1),
            types.UpdateNewMessage(message=sent, pts=3, pts_count=1),
            types.UpdateNewScheduledMessage(message=queued),
            types.UpdateQuickReplyMessage(message=shortcut),
            types.UpdateMessageID(id=14, random_id=-15),
        )
        result = types.UpdatesCombined(
            updates=updates[::-1] if operation == "edit" else updates, users=(), chats=(), date=120, seq_start=1, seq=1
        )
        sender = FakeSender([result])
        client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=storage_with_auth()))
        client._sender = sender
        async with client:
            if operation == "send":
                message = await client.send_message(peer, "submitted", random_id=-15)
                expected = sent
            elif operation == "edit":
                message = await client.edit_message(peer, 14, "submitted")
                expected = edited
            elif operation == "schedule":
                message = await client.send_message(peer, "submitted", random_id=-15, schedule_date=200)
                expected = queued
            elif operation == "reschedule":
                message = await client.edit_message(peer, 14, "submitted", schedule_date=200)
                expected = queued
            elif operation == "edit-shortcut":
                message = await client.edit_message(peer, 14, "submitted", quick_reply_shortcut_id=42)
                expected = shortcut
            else:
                target = (
                    types.InputQuickReplyShortcut(shortcut="hello")
                    if operation == "new-shortcut"
                    else types.InputQuickReplyShortcutId(shortcut_id=42)
                )
                message = await client.send_message(peer, "submitted", random_id=-15, quick_reply_shortcut=target)
                expected = shortcut
        assert message.raw is expected
        assert message.peer == peer and message.id == expected.id
        assert message.text == expected.message
        assert message.date == datetime.fromtimestamp(expected.date, UTC)

    run(scenario())


def test_shortcut_edit_ignores_a_message_from_another_shortcut() -> None:
    raw = types.Message(id=14, peer_id=types.PeerUser(user_id=7), message="other", date=100, quick_reply_shortcut_id=41)
    result = types.UpdateShort(update=types.UpdateQuickReplyMessage(message=raw), date=100)
    edited = message_from_update_result(
        result,
        fallback_peer=Peer(id=7, kind="self"),
        fallback_text="submitted",
        message_id=14,
        quick_reply_shortcut_id=42,
    )
    assert edited.id == 14 and edited.text == "submitted" and edited.raw is result


def test_immediate_scheduled_delivery_and_automatic_video_queueing() -> None:
    peer = Peer(id=7, kind="channel")
    raw_peer = types.PeerChannel(channel_id=7)
    delivered = types.Message(id=14, peer_id=raw_peer, message="delivered", date=100, out=True)
    sent = types.UpdateShort(update=types.UpdateNewChannelMessage(message=delivered, pts=1, pts_count=1), date=100)
    assert messages.message_from_send_result(sent, peer=peer, text="submitted", schedule_date=105).raw is delivered

    video = types.Message(id=13, peer_id=raw_peer, message="processing", date=200, video_processing_pending=True)
    queued = types.UpdateShort(update=types.UpdateNewScheduledMessage(message=video), date=100)
    assert messages.message_from_send_result(queued, peer=peer, text="submitted").raw is video


def test_single_assignment_in_update_short_still_matches_random_id() -> None:
    peer = Peer(id=7, kind="chat")
    result = types.UpdateShort(update=types.UpdateMessageID(id=18, random_id=-25), date=100)
    assert messages.message_from_send_result(result, peer=peer, text="sent", random_id=-25).id == 18
    assert messages.message_from_send_result(result, peer=peer, text="sent", random_id=25).id == 0


@pytest.mark.parametrize("chat", [False, True])
@pytest.mark.parametrize("out", [False, True])
def test_short_message_responses_must_be_outgoing_and_match_the_destination(chat: bool, out: bool) -> None:
    peer = Peer(id=7, kind="chat" if chat else "user", access_hash=77)
    entities = (types.MessageEntityItalic(offset=0, length=4),)
    raw = (
        types.UpdateShortChatMessage(
            id=25, out=out, from_id=50, chat_id=7, message="text", pts=1, pts_count=1, date=100, entities=entities
        )
        if chat
        else types.UpdateShortMessage(
            id=25, out=out, user_id=7, message="text", pts=1, pts_count=1, date=100, entities=entities
        )
    )
    message = messages.message_from_send_result(raw, peer=peer, text="submitted")
    if out:
        assert message == Message(
            id=25, peer=peer, text="text", date=datetime.fromtimestamp(100, UTC), entities=entities, raw=raw
        )
    else:
        assert message.id == 0 and message.text == "submitted"
    wrong_peer = Peer(id=7, kind="user" if chat else "chat")
    assert messages.message_from_send_result(raw, peer=wrong_peer, text="submitted").id == 0


def test_unmapped_send_prefers_the_only_outgoing_message_and_avoids_guessing_between_two() -> None:
    peer = Peer(id=7, kind="user")
    raw_peer = types.PeerUser(user_id=7)
    replies = tuple(
        types.UpdateNewMessage(
            message=types.Message(id=i, peer_id=raw_peer, date=100, message=str(i), out=i > 1), pts=i, pts_count=1
        )
        for i in (1, 2, 3)
    )
    result = types.Updates(updates=replies[:2], users=(), chats=(), date=100, seq=1)
    assert messages.message_from_send_result(result, peer=peer, text="submitted").id == 2
    ambiguous = types.Updates(updates=replies, users=(), chats=(), date=100, seq=1)
    fallback = messages.message_from_send_result(ambiguous, peer=peer, text="submitted")
    assert fallback.id == 0 and fallback.text == "submitted"


def test_server_entities_and_text_take_precedence_over_submitted_spans() -> None:
    peer = Peer(id=7, kind="user")
    submitted = (types.MessageEntityBold(offset=0, length=6),)
    result = types.UpdateShortSentMessage(id=20, pts=1, pts_count=1, date=100, entities=())
    assert messages.message_from_send_result(result, peer=peer, text="longer", entities=submitted).entities == ()
    for text, entities, expected in (("x", None, ()), ("longer", (), ()), ("longer", None, submitted)):
        raw = types.Message(id=20, peer_id=types.PeerUser(user_id=7), message=text, date=100, entities=entities)
        sent = messages.message_from_send_result(raw, peer=peer, text="longer", entities=submitted)
        edited = message_from_update_result(
            raw, fallback_peer=peer, fallback_text="longer", message_id=20, entities=submitted
        )
        assert sent.entities == edited.entities == expected


def test_delete_messages_rejects_empty_selection_before_peer_lookup() -> None:
    client = Client(ClientConfig(api_id=1, api_hash="offline", session_storage=InMemorySessionStorage()))
    with pytest.raises(ValueError):
        run(client.delete_messages("@unresolved", []))


@pytest.mark.parametrize("channel", [False, True])
def test_history_slices_preserve_returned_message_order(channel: bool) -> None:
    peer = Peer(id=7, kind="channel" if channel else "user", access_hash=99)
    raw_peer = types.PeerChannel(channel_id=7) if channel else types.PeerUser(user_id=7)
    items = (
        types.Message(id=14, peer_id=raw_peer, message="14", date=14),
        types.MessageService(id=13, peer_id=raw_peer, date=13, action=types.MessageActionHistoryClear()),
        types.Message(id=12, peer_id=raw_peer, message="12", date=12),
        types.MessageEmpty(id=11),
    )
    history = (
        types.MessagesChannelMessages(pts=7, count=9, messages=items, topics=(), chats=(), users=())
        if channel
        else types.MessagesMessagesSlice(count=9, messages=items, topics=(), chats=(), users=())
    )
    result = messages.messages_from_history_result(history, fallback_peer=peer)
    assert [(message.id, message.peer) for message in result] == [(14, peer), (12, peer)]


@pytest.mark.parametrize("text", ["\ud800", "**x**\ud800", "\\\ud800"])
def test_surrogates_after_last_span_are_not_measured(text: str) -> None:
    parsed = messages.parse_message_text(text, "md")

    assert parsed.text == ("x\ud800" if text.startswith("**") else "\ud800")


@pytest.mark.parametrize("text", ["\ud800****", "**\ud800**", "**x**\ud800__y__", "\\\ud800__x__"])
def test_surrogates_in_measured_prefixes_and_spans_still_raise(text: str) -> None:
    with pytest.raises(UnicodeEncodeError):
        messages.parse_message_text(text, "md")


@pytest.mark.parametrize("parse_mode", [None, "", "plain", "text", "none"])
def test_plain_modes_preserve_markers_escapes_and_surrogates(parse_mode: str | None) -> None:
    text = "\ud800\\* **😀**"

    parsed = messages.parse_message_text(text, parse_mode)

    assert parsed.text == text
    assert parsed.entities == ()


@pytest.mark.parametrize("repeat_count", [128, 256])
def test_utf16_accounting_work_is_bounded_by_rendered_text(monkeypatch: pytest.MonkeyPatch, repeat_count: int) -> None:
    measured_characters = 0
    utf16_length = messages._utf16_length

    def measure(value: str) -> int:
        nonlocal measured_characters
        measured_characters += len(value)
        return utf16_length(value)

    monkeypatch.setattr(messages, "_utf16_length", measure)

    parsed = messages.parse_message_text("p😀\\*__λ__**🦊**" * repeat_count, "md")

    assert parsed.text == "p😀*λ🦊" * repeat_count
    assert parsed.entities == tuple(entity for index in range(repeat_count) for entity in (types.MessageEntityItalic(offset=7 * index + 4, length=1), types.MessageEntityBold(offset=7 * index + 5, length=2)))  # fmt: skip
    assert 0 < measured_characters <= len(parsed.text)


@pytest.mark.parametrize("operation", ["send", "edit", "caption"])
@pytest.mark.parametrize("formatting", ["markdown", "plain", "explicit", "empty-explicit"])
def test_public_message_and_caption_callers_preserve_formatting(monkeypatch: pytest.MonkeyPatch, operation: str, formatting: str) -> None:  # fmt: skip
    async def scenario() -> None:
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=InMemorySessionStorage()))
        requests: list[object] = []

        async def invoke(request: object, **kwargs: object) -> object:
            requests.append(request)
            return types.Updates(updates=(), users=(), chats=(), date=1_700_000_000, seq=1)

        monkeypatch.setattr(client, "invoke", invoke)
        source = "😀 \\* **x🦊**"
        explicit = (types.MessageEntityCode(offset=0, length=2),)
        if formatting == "markdown":
            parse_mode = "md"
            entities = None
            expected_text = "😀 * x🦊"
            expected_entities = (types.MessageEntityBold(offset=5, length=3),)
        elif formatting == "plain":
            parse_mode = None
            entities = None
            expected_text = source
            expected_entities = ()
        else:
            expected_entities = explicit if formatting == "explicit" else ()
            parse_mode = "html"
            entities = expected_entities
            expected_text = source
        peer = Peer(id=7, kind="user", access_hash=77)
        if operation == "send":
            result = await client.send_message(peer, source, parse_mode=parse_mode, entities=entities)
            expected_request_type = functions.MessagesSendMessage
        elif operation == "edit":
            result = await client.edit_message(peer, 21, source, parse_mode=parse_mode, entities=entities)
            expected_request_type = functions.MessagesEditMessage
        else:
            location = types.InputDocumentFileLocation(id=17, access_hash=37, file_reference=b"offline", thumb_size="")
            result = await client.send_file(peer, encode_file_id(location), caption=source, parse_mode=parse_mode, entities=entities)  # fmt: skip
            expected_request_type = functions.MessagesSendMedia

        assert len(requests) == 1
        request = requests[0]
        assert isinstance(request, expected_request_type)
        assert request.message == expected_text
        assert request.entities == (expected_entities or None)
        assert result.text == expected_text
        assert result.entities == expected_entities

    event_loop.run(scenario())
