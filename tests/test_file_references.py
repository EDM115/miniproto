from __future__ import annotations

import asyncio
import gc
import weakref
from typing import Any

import pytest

from miniproto import (
    AsyncFileReferenceRefresher,
    Client,
    ClientConfig,
    FileReferenceSource,
    InMemorySessionStorage,
    Peer,
    encode_file_id,
    input_media_from_file_id,
    media_from_file_id,
)
from miniproto.errors import BadRequest, Forbidden, NotFound, Unauthorized
from miniproto.file_id import MAX_FILE_REFERENCE_LENGTH
from miniproto.media import MediaDownloadError, download_file, media_from_raw
from miniproto.media.references import FileReferenceCache
from miniproto.raw import functions, types
from miniproto.raw.base import TLRequest


def _document(
    reference: bytes = b"old", *, identifier: int = 17, access_hash: int = -22, attributes: tuple[object, ...] = ()
) -> types.Document:
    return types.Document(
        id=identifier,
        access_hash=access_hash,
        file_reference=reference,
        date=1,
        dc_id=2,
        mime_type="video/mp4",
        size=16,
        attributes=attributes,
    )


def _photo(reference: bytes = b"old") -> types.Photo:
    return types.Photo(
        id=17,
        access_hash=-22,
        file_reference=reference,
        date=1,
        dc_id=2,
        sizes=(types.PhotoSize(type="x", w=10, h=10, size=16),),
    )


def _message(
    reference: bytes = b"old",
    *,
    number: int = 5,
    peer: object | None = None,
    shortcut: int | None = None,
    media: object | None = None,
    protected: bool = False,
    ttl_period: int | None = None,
) -> types.Message:
    return types.Message(
        id=number,
        peer_id=peer or types.PeerUser(user_id=8),
        message="",
        date=1,
        noforwards=protected,
        ttl_period=ttl_period,
        quick_reply_shortcut_id=shortcut,
        media=media or types.MessageMediaDocument(document=_document(reference)),
    )


def _messages(*messages: object, chats: tuple[object, ...] = ()) -> types.MessagesMessages:
    return types.MessagesMessages(messages=messages, users=(), chats=chats, topics=())


def _location(reference: bytes = b"old", *, thumb: str = "m", identifier: int = 17) -> types.InputDocumentFileLocation:
    return types.InputDocumentFileLocation(id=identifier, access_hash=-22, file_reference=reference, thumb_size=thumb)


def _profile(*, protected: bool, photo: object | None = None) -> types.UsersUserFull:
    full = types.UserFull(
        id=8,
        settings=types.PeerSettings(),
        notify_settings=types.PeerNotifySettings(),
        common_chats_count=0,
        noforwards_peer_enabled=protected,
        profile_photo=photo,
    )
    return types.UsersUserFull(full_user=full, chats=(), users=())


async def _resolve(peer: Peer) -> Peer:
    return Peer(id=peer.id, kind=peer.kind, access_hash=-777)


class _Replies:
    def __init__(self, cache: FileReferenceCache, *results: object) -> None:
        self.cache = cache
        self.results = list(results)
        self.requests: list[object] = []

    async def __call__(self, request: object) -> object:
        assert isinstance(request, TLRequest)
        assert type(request).deserialize(request.serialize()) == request
        self.requests.append(request)
        assert self.results, f"unexpected {type(request).__name__} request"
        result = self.results.pop(0)
        if isinstance(result, BaseException):
            raise result
        self.cache.observe(request, result)
        return result


async def _refresh(
    cache: FileReferenceCache, replies: _Replies, *, source: object | None = None, location: object | None = None
) -> object:
    selected = location or _location()
    refresh = cache.refresher(source if source is not None else selected, replies, _resolve)
    return await refresh(selected) if refresh is not None else selected


@pytest.mark.parametrize(
    "route", ["ordinary", "channel", "quick", "scheduled", "scheduled-history", "scheduled-update"]
)
def test_message_scope_and_shortcut_select_exact_lookup(route: str) -> None:
    cache = FileReferenceCache()
    peer = types.PeerChannel(channel_id=8) if route == "channel" else types.PeerUser(user_id=8)
    shortcut = 3 if route == "quick" else None
    old = _message(peer=peer, shortcut=shortcut)
    new = _message(b"fresh", peer=peer, shortcut=shortcut)
    single = (types.InputMessageID(id=5),)
    expected: object
    if route.startswith("scheduled"):
        target = types.InputPeerUser(user_id=8, access_hash=-777)
        expected = functions.MessagesGetScheduledMessages(peer=target, id=(5,))
        if route == "scheduled-update":
            cache.observe_update(types.UpdateNewScheduledMessage(message=old))
        else:
            request = expected if route == "scheduled" else functions.MessagesGetScheduledHistory(peer=target, hash=0)
            cache.observe(request, _messages(old))
    elif route == "quick":
        cache.observe_update(types.UpdateQuickReplyMessage(message=old))
        expected = functions.MessagesGetQuickReplyMessages(shortcut_id=3, id=(5,), hash=0)
    elif route == "channel":
        cache.observe_update(types.UpdateEditChannelMessage(message=old, pts=50, pts_count=1))
        expected = functions.ChannelsGetMessages(channel=types.InputChannel(channel_id=8, access_hash=-777), id=single)
    else:
        cache.observe_update(types.UpdateNewMessage(message=old, pts=50, pts_count=1))
        expected = functions.MessagesGetMessages(id=single)
    replies = _Replies(cache, _messages(new))
    source = media_from_raw(old) if route.startswith("scheduled") else encode_file_id(old)
    assert asyncio.run(_refresh(cache, replies, source=source)) == _location(b"fresh")
    assert replies.requests == [expected]


@pytest.mark.parametrize(
    "failure",
    [
        BadRequest("MESSAGE_ID_INVALID"),
        Forbidden("CHANNEL_PRIVATE"),
        NotFound(),
        _messages(),
        _messages(_message(number=7)),
    ],
)
def test_unavailable_or_unchanged_source_uses_next_origin_once(failure: object) -> None:
    cache = FileReferenceCache()
    cache.observe(None, _messages(_message(), _message(number=7), _message(number=7)))
    replies = _Replies(cache, failure, _messages(_message(b"new")))
    assert asyncio.run(_refresh(cache, replies)) == _location(b"new")
    assert replies.requests == [
        functions.MessagesGetMessages(id=(types.InputMessageID(id=number),)) for number in (7, 5)
    ]


def test_cache_saves_neither_a_message_body_nor_the_original_media_wrapper() -> None:
    cache = FileReferenceCache()
    raw = _message()
    assert isinstance(raw.media, types.MessageMediaDocument)
    message, document = weakref.ref(raw), weakref.ref(raw.media.document)
    cache.observe_update(raw)
    del raw
    gc.collect()
    assert message() is document() is None
    assert asyncio.run(_refresh(cache, _Replies(cache, _messages(_message(b"new"))))) == _location(b"new")


def test_file_and_origin_eviction_limit_retries_and_refresh_order() -> None:
    cache = FileReferenceCache(capacity=2)
    for i in range(1, 25):
        cache.observe_update(_message(number=i))
    replies = _Replies(cache, *[_messages() for _ in range(4)])
    assert asyncio.run(_refresh(cache, replies)) == _location()
    assert replies.requests == [
        functions.MessagesGetMessages(id=(types.InputMessageID(id=number),)) for number in (24, 23, 22, 21)
    ]
    for identifier in (18, 17, 19):
        cache.observe_update(
            _message(media=types.MessageMediaDocument(document=_document(b"latest", identifier=identifier)))
        )
    for identifier, ref in [(17, b"latest"), (18, b"old"), (19, b"latest")]:
        assert asyncio.run(_refresh(cache, _Replies(cache), location=_location(identifier=identifier))) == _location(
            ref, identifier=identifier
        )


def test_detached_references_reuse_newest_observation_without_reverting_on_an_old_message() -> None:
    cache = FileReferenceCache()
    old = _message()
    cache.observe_update(_message(b"current"))
    cache.observe_update(_message(b""))
    cache.observe_update(_message(b"x" * (MAX_FILE_REFERENCE_LENGTH + 1)))
    replies = _Replies(cache)
    assert asyncio.run(_refresh(cache, replies, source=old)) == _location(b"current")
    assert asyncio.run(_refresh(cache, replies, source=media_from_file_id(encode_file_id(old)))) == _location(
        b"current"
    )
    assert asyncio.run(_refresh(cache, replies, location=_location(b""))) == _location(b"current")
    assert not replies.requests


@pytest.mark.parametrize(
    "replacement",
    [
        types.MessageMediaDocument(document=_document(b"new", identifier=999)),
        types.MessageMediaDocument(document=_document(b"new", access_hash=777)),
        types.MessageMediaPhoto(photo=_photo(b"new")),
    ],
)
def test_a_message_edit_cannot_change_kind_id_or_access_hash(replacement: object) -> None:
    cache = FileReferenceCache()
    cache.observe_update(_message())
    with pytest.raises(MediaDownloadError, match="identity changed"):
        asyncio.run(_refresh(cache, _Replies(cache, _messages(_message(media=replacement)))))
    original = input_media_from_file_id(encode_file_id(_document()))
    assert (
        asyncio.run(cache.refresh_media(original, _Replies(cache, _messages(_message(media=replacement))), _resolve))
        is original
    )


@pytest.mark.parametrize(
    "wrong_origin",
    [_message(b"new", number=6), _message(b"new", peer=types.PeerChat(chat_id=8)), _message(b"new", shortcut=1)],
)
def test_wrong_source_cannot_refresh_an_edited_message(wrong_origin: object) -> None:
    cache = FileReferenceCache()
    cache.observe_update(_message())
    assert asyncio.run(_refresh(cache, _Replies(cache, _messages(wrong_origin)))) == _location()
    assert asyncio.run(_refresh(cache, _Replies(cache, _messages(_message(b"confirmed"))))) == _location(b"confirmed")


def test_an_attached_message_is_an_origin_and_never_a_new_reference() -> None:
    cache = FileReferenceCache()
    replies = _Replies(cache, _messages(_message(b"confirmed")))
    assert asyncio.run(_refresh(cache, replies, source=_message(b"even older"))) == _location(b"confirmed")
    assert len(replies.requests) == 1


def test_client_instances_do_not_share_file_references() -> None:
    first, second = FileReferenceCache(), FileReferenceCache()
    first.observe_update(_message(b"first-login"))
    assert asyncio.run(_refresh(second, _Replies(second))) == _location()
    second.observe_update(_message(b"second-login"))
    assert asyncio.run(_refresh(first, _Replies(first))) == _location(b"first-login")
    assert asyncio.run(_refresh(second, _Replies(second))) == _location(b"second-login")


@pytest.mark.parametrize("photo", [True, False])
def test_send_renews_only_the_requested_file_and_preserves_flags(photo: bool) -> None:
    cache = FileReferenceCache()
    old = _photo() if photo else _document()
    new = _photo(b"new") if photo else _document(b"new")
    source = types.MessageMediaPhoto(photo=old) if photo else types.MessageMediaDocument(document=old)
    refreshed = types.MessageMediaPhoto(photo=new) if photo else types.MessageMediaDocument(document=new)
    cache.observe_update(_message(media=source))
    media = input_media_from_file_id(encode_file_id(old), spoiler=True, video_timestamp=7, ttl_seconds=4)
    replies = _Replies(cache, _messages(_message(media=refreshed)))
    assert asyncio.run(cache.refresh_media(media, replies, _resolve)) == input_media_from_file_id(
        encode_file_id(new), spoiler=True, video_timestamp=7, ttl_seconds=4
    )
    assert media == input_media_from_file_id(encode_file_id(old), spoiler=True, video_timestamp=7, ttl_seconds=4)
    assert len(replies.requests) == 1


def test_multi_file_send_is_left_unchanged() -> None:
    cache = FileReferenceCache()
    cache.observe_update(_message(b"new"))
    media = input_media_from_file_id(
        encode_file_id(_document()), video_cover=types.InputPhoto(id=99, access_hash=22, file_reference=b"cover")
    )
    assert asyncio.run(cache.refresh_media(media, _Replies(cache), _resolve)) is media


@pytest.mark.parametrize("protection", ["noforwards", "timed", "once"])
def test_protected_sources_do_not_supply_cached_references_or_sticker_origins(protection: str) -> None:
    cache = FileReferenceCache()
    sticker = types.DocumentAttributeSticker(alt="x", stickerset=types.InputStickerSetID(id=15, access_hash=7))
    protected = _message(
        media=types.MessageMediaDocument(
            document=_document(b"secret", attributes=(sticker,)),
            ttl_seconds={"noforwards": None, "timed": 6, "once": 0x7FFFFFFF}[protection],
        ),
        protected=protection == "noforwards",
    )
    cache.observe_update(_message())
    cache.observe_update(protected)
    assert cache.refresher(protected, _Replies(cache), _resolve) is None
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


@pytest.mark.parametrize("guard", ["chat", "channel", "user", "update"])
def test_conversation_protection_revokes_cached_origins(guard: str) -> None:
    cache = FileReferenceCache()
    if guard == "channel":
        message = _message(peer=types.PeerChannel(channel_id=8))
    elif guard == "chat":
        message = _message(peer=types.PeerChat(chat_id=8))
    else:
        message = _message()
    cache.observe_update(message)
    assert not cache.is_protected(message)
    if guard == "channel":
        cache.observe_chats((types.Channel(id=8, title="", photo=types.ChatPhotoEmpty(), date=1, noforwards=True),))
        cache.observe_chats((types.Channel(id=8, title="", photo=types.ChatPhotoEmpty(), date=1, min=True),))
    elif guard == "chat":
        cache.observe_chats(
            (
                types.Chat(
                    id=8,
                    title="",
                    photo=types.ChatPhotoEmpty(),
                    date=1,
                    participants_count=3,
                    version=1,
                    noforwards=True,
                ),
            )
        )
    elif guard == "user":
        cache.observe(None, _profile(protected=True))
    else:
        cache.observe_update(
            types.MessageService(
                id=9,
                peer_id=message.peer_id,
                date=1,
                action=types.MessageActionNoForwardsToggle(prev_value=False, new_value=True),
            )
        )
    assert cache.is_protected(message)
    assert cache.is_protected(media_from_raw(message))
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()
    cache.clear()
    assert not cache.is_protected(message)


def test_protection_on_renewal_does_not_fall_back_to_another_source() -> None:
    cache = FileReferenceCache()
    cache.observe(None, _messages(_message(number=4), _message()))
    replies = _Replies(cache, _messages(_message(b"secret", protected=True)))
    with pytest.raises(MediaDownloadError, match="protected"):
        asyncio.run(_refresh(cache, replies))
    assert len(replies.requests) == 1
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


def test_explicit_forwarding_restrictions_stop_renewal_for_all_origins() -> None:
    cache = FileReferenceCache()
    cache.observe(None, _messages(_message(number=4), _message()))
    replies = _Replies(cache, Forbidden("CHAT_FORWARDS_RESTRICTED"))
    assert asyncio.run(_refresh(cache, replies)) == _location()
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


def test_revoking_a_conversation_during_an_inflight_lookup_prevents_reuse() -> None:
    async def scenario() -> None:
        cache = FileReferenceCache()
        cache.observe_update(_message())

        async def invoke(request: object) -> object:
            cache.observe(None, _profile(protected=True))
            result = _messages(_message(b"secret"))
            cache.observe(request, result)
            return result

        renew = cache.refresher(_location(), invoke, _resolve)
        assert renew is not None
        with pytest.raises(MediaDownloadError, match="protected"):
            await renew(_location())
        assert await _refresh(cache, _Replies(cache)) == _location()

    asyncio.run(scenario())


@pytest.mark.parametrize("step", ["before", "resolve", "request"])
def test_old_callbacks_cannot_touch_or_repopulate_a_new_login(step: str) -> None:
    async def scenario() -> None:
        cache = FileReferenceCache()
        old = _message(peer=types.PeerChannel(channel_id=3))
        cache.observe_update(old)

        async def resolve(peer: Peer) -> Peer:
            assert step != "before"
            if step == "resolve":
                cache.clear()
            return await _resolve(peer)

        async def invoke(_request: object) -> object:
            assert step == "request"
            cache.clear()
            return _messages(_message(b"must-not-be-saved", peer=old.peer_id))

        renew = cache.refresher(old, invoke, resolve)
        assert renew is not None
        if step == "before":
            cache.clear()
        with pytest.raises(ConnectionError, match="login changed"):
            await renew(_location())
        assert await _refresh(cache, _Replies(cache)) == _location()

    asyncio.run(scenario())


def test_overlapping_downloads_share_one_renewal_and_preserve_distinct_thumbnails() -> None:
    async def scenario() -> None:
        cache = FileReferenceCache()
        cache.observe_update(_message())
        calls = 0

        async def invoke(_request: object) -> object:
            nonlocal calls
            calls += 1
            await asyncio.sleep(0)
            return _messages(_message(b"shared"))

        renew = cache.refresher(_location(), invoke, _resolve)
        assert renew is not None
        assert await asyncio.gather(renew(_location()), renew(_location(thumb="x"))) == [
            _location(b"shared"),
            _location(b"shared", thumb="x"),
        ]
        assert calls == 1

    asyncio.run(scenario())


def test_unauthorized_refresh_does_not_retry_other_sources() -> None:
    cache = FileReferenceCache()
    cache.observe(None, _messages(_message(number=4), _message()))
    with pytest.raises(Unauthorized):
        asyncio.run(_refresh(cache, _Replies(cache, Unauthorized())))


def test_exhausted_refresh_preserves_the_original_download_error() -> None:
    async def scenario() -> None:
        cache = FileReferenceCache()
        cache.observe_update(_message())
        error = BadRequest("FILE_REFERENCE_INVALID")

        async def invoke(_request: object, **_kwargs: Any) -> object:
            raise error

        refresh = cache.refresher(_location(), _Replies(cache, _messages()), _resolve)
        with pytest.raises(BadRequest) as raised:
            await download_file(invoke, _location(), total_size=1, file_reference_refresher=refresh)
        assert raised.value is error

    asyncio.run(scenario())


@pytest.mark.parametrize("attribute_type", [types.DocumentAttributeSticker, types.DocumentAttributeCustomEmoji])
def test_missing_message_can_fall_back_to_a_sticker_set(attribute_type: Any) -> None:
    cache = FileReferenceCache()
    sticker_set = types.InputStickerSetID(id=12, access_hash=-28)
    sticker = _document(attributes=(attribute_type(alt="ok", stickerset=sticker_set),))
    original = _message(media=types.MessageMediaDocument(document=sticker))
    cache.observe_update(original)
    result = types.MessagesStickerSet(
        set=types.StickerSet(id=12, access_hash=-28, title="Test", short_name="test", count=1, hash=7),
        packs=(),
        keywords=(),
        documents=(_document(b"sticker"),),
    )
    replies = _Replies(cache, _messages(), result)
    assert asyncio.run(_refresh(cache, replies)) == _location(b"sticker")
    assert replies.requests[-1] == functions.MessagesGetStickerSet(stickerset=sticker_set, hash=0)


@pytest.mark.parametrize("context", ["profiles", "full", "self"])
def test_profile_uses_exact_user_and_photo_cursor(context: str) -> None:
    cache = FileReferenceCache()
    target = types.InputUserSelf() if context == "self" else types.InputUser(user_id=8, access_hash=-777)
    if context == "full":
        expected: object = functions.UsersGetFullUser(id=target)
        cache.observe(expected, _profile(protected=False, photo=_photo()))
        replies = _Replies(cache, _profile(protected=False, photo=_photo(b"new")))
    else:
        cache.observe(
            functions.PhotosGetUserPhotos(user_id=target, offset=0, max_id=0, limit=20),
            types.PhotosPhotos(photos=(_photo(),), users=()),
        )
        replies = _Replies(cache, types.PhotosPhotosSlice(count=1, photos=(_photo(b"new"),), users=()))
        expected = functions.PhotosGetUserPhotos(user_id=target, offset=-1, max_id=17, limit=1)
    location = types.InputPhotoFileLocation(id=17, access_hash=-22, file_reference=b"old", thumb_size="x")
    assert asyncio.run(_refresh(cache, replies, location=location)) == types.InputPhotoFileLocation(
        id=17, access_hash=-22, file_reference=b"new", thumb_size="x"
    )
    assert replies.requests == [expected]


@pytest.mark.parametrize("context", ["update", "peer", "method", "message"])
def test_stories_keep_parent_owner_even_when_from_id_is_absent(context: str) -> None:
    cache = FileReferenceCache()

    def story(reference: bytes) -> types.StoryItem:
        return types.StoryItem(
            id=99, date=1, expire_date=10, media=types.MessageMediaDocument(document=_document(reference))
        )

    parent = types.PeerChannel(channel_id=12)
    target = types.InputPeerChannel(channel_id=12, access_hash=-777)
    if context == "update":
        cache.observe_update(types.UpdateStory(peer=parent, story=story(b"old")))
    elif context == "peer":
        cache.observe(
            functions.StoriesGetPeerStories(peer=target),
            types.StoriesPeerStories(
                stories=types.PeerStories(peer=parent, stories=(story(b"old"),)), chats=(), users=()
            ),
        )
    elif context == "method":
        cache.observe(
            functions.StoriesGetPinnedStories(peer=target, offset_id=0, limit=2),
            types.StoriesStories(count=1, stories=(story(b"old"),), users=(), chats=()),
        )
    else:
        cache.observe_update(_message(media=types.MessageMediaStory(peer=parent, id=99, story=story(b"old"))))
    replies = _Replies(cache, types.StoriesStories(count=1, stories=(story(b"new"),), users=(), chats=()))
    assert asyncio.run(_refresh(cache, replies)) == _location(b"new")
    assert replies.requests == [functions.StoriesGetStoriesByID(peer=target, id=(99,))]


@pytest.mark.parametrize("context", ["gifs", "ringtones", "hash"])
def test_other_document_origins_require_matching_file_identity(context: str) -> None:
    cache = FileReferenceCache()
    request: object

    def result(reference: bytes) -> object:
        if context == "gifs":
            return types.MessagesSavedGifs(hash=12, gifs=(_document(reference),))
        if context == "ringtones":
            return types.AccountSavedRingtones(hash=12, ringtones=(_document(reference),))
        return _document(reference)

    if context == "gifs":
        request = functions.MessagesGetSavedGifs(hash=0)
    elif context == "ringtones":
        request = functions.AccountGetSavedRingtones(hash=0)
    else:
        request = functions.MessagesGetDocumentByHash(sha256=b"1" * 32, size=16, mime_type="video/mp4")
    cache.observe(request, result(b"old"))
    replies = _Replies(cache, result(b"new"))
    assert asyncio.run(_refresh(cache, replies)) == _location(b"new")
    assert replies.requests == [request]


@pytest.mark.parametrize("context", ["reply", "webpage", "service"])
def test_nested_message_files_refresh_from_the_containing_message(context: str) -> None:
    cache = FileReferenceCache()

    def message(reference: bytes) -> object:
        peer = types.PeerUser(user_id=8)
        if context == "service":
            return types.MessageService(
                id=5, peer_id=peer, date=1, action=types.MessageActionChatEditPhoto(photo=_photo(reference))
            )
        if context == "reply":
            reply = types.MessageReplyHeader(
                reply_to_msg_id=4, reply_media=types.MessageMediaPhoto(photo=_photo(reference))
            )
            return types.Message(id=5, peer_id=peer, date=1, message="response", reply_to=reply)
        page = types.WebPage(
            id=33, url="https://example.com", display_url="example.com", hash=7, photo=_photo(reference)
        )
        return _message(media=types.MessageMediaWebPage(webpage=page))

    cache.observe(None, _messages(message(b"old")))
    replies = _Replies(cache, _messages(message(b"new")))
    selected = types.InputPhotoFileLocation(id=17, access_hash=-22, file_reference=b"old", thumb_size="m")
    assert asyncio.run(_refresh(cache, replies, location=selected)) == types.InputPhotoFileLocation(
        id=17, access_hash=-22, file_reference=b"new", thumb_size="m"
    )
    assert replies.requests == [functions.MessagesGetMessages(id=(types.InputMessageID(id=5),))]


def test_ephemeral_replies_and_uncommitted_update_envelopes_do_not_populate_the_cache() -> None:
    cache = FileReferenceCache()
    reply = types.MessageReplyHeader(
        reply_to_ephemeral=True, reply_media=types.MessageMediaDocument(document=_document(b"ephemeral"))
    )
    cache.observe(
        None,
        _messages(types.Message(id=5, peer_id=types.PeerUser(user_id=8), date=1, message="response", reply_to=reply)),
    )
    event = types.UpdateNewMessage(message=_message(b"uncommitted"), pts=3, pts_count=1)
    cache.observe(None, types.Updates(updates=(event,), chats=(), users=(), date=1, seq=1))
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()
    cache.observe_update(event)
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location(b"uncommitted")


def test_cancelled_lookup_releases_the_key_for_a_subsequent_download() -> None:
    async def scenario() -> None:
        cache = FileReferenceCache()
        cache.observe_update(_message())
        began = asyncio.Event()

        async def stalled(_request: object) -> object:
            began.set()
            await asyncio.Event().wait()

        renew = cache.refresher(_location(), stalled, _resolve)
        assert renew is not None

        async def attempt() -> object:
            return await renew(_location())

        task = asyncio.create_task(attempt())
        await asyncio.wait_for(began.wait(), 1)
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task
        replies = _Replies(cache, _messages(_message(b"next")))
        assert await asyncio.wait_for(_refresh(cache, replies), 1) == _location(b"next")

    asyncio.run(scenario())


@pytest.mark.parametrize("role", ["story", "profile"])
def test_resolving_own_numeric_user_to_self_keeps_the_original_file_source(role: str) -> None:
    cache = FileReferenceCache()

    async def resolve_self(peer: Peer) -> Peer:
        return Peer(id=peer.id, kind="self")

    location = types.InputPhotoFileLocation(id=17, access_hash=-22, file_reference=b"old", thumb_size="m")
    expected: object
    if role == "profile":
        cache.observe(
            functions.PhotosGetUserPhotos(
                user_id=types.InputUser(user_id=8, access_hash=22), limit=5, offset=0, max_id=0
            ),
            types.PhotosPhotos(photos=(_photo(),), users=()),
        )
        replies = _Replies(cache, types.PhotosPhotos(photos=(_photo(b"fresh"),), users=()))
        expected = functions.PhotosGetUserPhotos(user_id=types.InputUserSelf(), limit=1, offset=-1, max_id=17)
    else:

        def story(reference: bytes) -> types.StoryItem:
            return types.StoryItem(
                id=99, date=1, expire_date=10, media=types.MessageMediaPhoto(photo=_photo(reference))
            )

        cache.observe_update(types.UpdateStory(peer=types.PeerUser(user_id=8), story=story(b"old")))
        replies = _Replies(cache, types.StoriesStories(count=1, stories=(story(b"fresh"),), users=(), chats=()))
        expected = functions.StoriesGetStoriesByID(peer=types.InputPeerSelf(), id=(99,))

    async def scenario() -> None:
        refresh = cache.refresher(location, replies, resolve_self)
        assert refresh is not None
        assert await refresh(location) == types.InputPhotoFileLocation(
            id=17, access_hash=-22, file_reference=b"fresh", thumb_size="m"
        )

    asyncio.run(scenario())
    assert replies.requests == [expected]


def test_batch_protection_revokes_only_files_with_affected_origins() -> None:
    cache = FileReferenceCache()
    for channel in (1, 2, 3):
        media = types.MessageMediaDocument(document=_document(b"latest", identifier=channel))
        cache.observe_update(_message(peer=types.PeerChannel(channel_id=channel), media=media))
    cache.observe_chats(
        types.Channel(id=channel, title="", photo=types.ChatPhotoEmpty(), date=1, noforwards=True)
        for channel in (1, 3, 70)
    )
    for channel, reference in [(1, b"old"), (2, b"latest"), (3, b"old")]:
        assert asyncio.run(_refresh(cache, _Replies(cache), location=_location(identifier=channel))) == _location(
            reference, identifier=channel
        )


def test_recently_reused_files_survive_capacity_pressure() -> None:
    cache = FileReferenceCache(capacity=2)
    for identifier in (1, 2):
        cache.observe_update(
            _message(media=types.MessageMediaDocument(document=_document(b"cached", identifier=identifier)))
        )
    replies = _Replies(cache)
    assert asyncio.run(_refresh(cache, replies, location=_location(identifier=1))) == _location(b"cached", identifier=1)
    cache.observe_update(_message(media=types.MessageMediaDocument(document=_document(b"latest", identifier=3))))
    assert asyncio.run(_refresh(cache, replies, location=_location(identifier=1))) == _location(b"cached", identifier=1)
    assert asyncio.run(_refresh(cache, replies, location=_location(identifier=2))) == _location(identifier=2)


def test_too_many_protection_flags_disable_reuse_until_login_reset(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("miniproto.media.references._MAX_PROTECTED_PEERS", 2)
    cache = FileReferenceCache()
    cache.observe_update(_message(b"fresh"))
    cache.observe_chats(
        types.Channel(id=channel, title="", photo=types.ChatPhotoEmpty(), date=1, noforwards=True)
        for channel in (1, 2, 3)
    )
    assert cache.is_protected(_message())
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()
    cache.clear()
    assert not cache.is_protected(_message())


def test_initial_empty_reference_can_be_renewed_from_the_source() -> None:
    cache = FileReferenceCache()
    cache.observe_update(_message(b""))
    replies = _Replies(cache, _messages(_message(b"fresh")))
    assert asyncio.run(_refresh(cache, replies, location=_location(b""))) == _location(b"fresh")
    assert len(replies.requests) == 1


def _check_lookup(cache: FileReferenceCache, expected: object, result: object, *, photo: bool = False) -> None:
    replies = _Replies(cache, result)
    if photo:
        original = types.InputPhotoFileLocation(id=17, access_hash=-22, file_reference=b"old", thumb_size="m")
        assert asyncio.run(_refresh(cache, replies, location=original)) == types.InputPhotoFileLocation(
            id=17, access_hash=-22, file_reference=b"new", thumb_size="m"
        )
    else:
        assert asyncio.run(_refresh(cache, replies)) == _location(b"new")
    assert replies.requests == [expected]


def _wallpaper(reference: bytes, *, number: int = 77) -> types.WallPaper:
    return types.WallPaper(id=number, access_hash=-91, document=_document(reference), slug="test")


def _theme(reference: bytes, *, background: bool = False) -> types.Theme:
    if background:
        settings = (
            types.ThemeSettings(base_theme=types.BaseThemeClassic(), accent_color=3, wallpaper=_wallpaper(reference)),
        )
        return types.Theme(id=66, access_hash=44, title="Night", slug="night", settings=settings)
    return types.Theme(id=66, access_hash=44, title="Night", slug="night", document=_document(reference))


@pytest.mark.parametrize("route", ["update", "list", "vector", "theme", "service"])
def test_wallpaper_document_refresh_uses_its_own_stable_id(route: str) -> None:
    cache = FileReferenceCache()
    original = _wallpaper(b"old")
    target = types.InputWallPaper(id=77, access_hash=-91)
    if route == "list":
        cache.observe(functions.AccountGetWallPapers(hash=4), types.AccountWallPapers(hash=5, wallpapers=(original,)))
    elif route == "vector":
        cache.observe(functions.AccountGetMultiWallPapers(wallpapers=(target,)), (original,))
    elif route == "theme":
        cache.observe(None, _theme(b"old", background=True))
    elif route == "service":
        cache.observe_update(
            types.MessageService(
                id=5,
                peer_id=types.PeerUser(user_id=8),
                date=1,
                action=types.MessageActionSetChatWallPaper(wallpaper=original),
            )
        )
        replies = _Replies(cache, _messages(), _wallpaper(b"new"))
        assert asyncio.run(_refresh(cache, replies)) == _location(b"new")
        assert replies.requests == [
            functions.MessagesGetMessages(id=(types.InputMessageID(id=5),)),
            functions.AccountGetWallPaper(wallpaper=target),
        ]
        return
    else:
        cache.observe_update(types.UpdatePeerWallpaper(peer=types.PeerUser(user_id=8), wallpaper=original))
    _check_lookup(cache, functions.AccountGetWallPaper(wallpaper=target), _wallpaper(b"new"))


@pytest.mark.parametrize("theme_format", ["tdesktop", ""])
def test_theme_preserves_selected_format_and_never_uses_an_update_method(theme_format: str) -> None:
    cache = FileReferenceCache()
    if theme_format:
        cache.observe(
            functions.AccountGetThemes(format=theme_format, hash=5),
            types.AccountThemes(hash=8, themes=(_theme(b"old"),)),
        )
    else:
        cache.observe_update(types.UpdateTheme(theme=_theme(b"old")))
    _check_lookup(
        cache,
        functions.AccountGetTheme(format=theme_format, theme=types.InputTheme(id=66, access_hash=44)),
        _theme(b"new"),
    )


@pytest.mark.parametrize("route", ["favorite", "recent", "featured", "attached", "shortname"])
def test_sticker_collections_resolve_a_set_instead_of_changing_favorites(route: str) -> None:
    cache = FileReferenceCache()
    target = types.InputStickerSetID(id=99, access_hash=-44)
    group = types.StickerSet(id=99, access_hash=-44, title="Set", short_name="test", count=1, hash=4)
    if route == "shortname":
        target = types.InputStickerSetShortName(short_name="TEST")
    sticker = _document(attributes=(types.DocumentAttributeSticker(alt="!", stickerset=target),))
    if route in {"favorite", "shortname"}:
        cache.observe(
            functions.MessagesGetFavedStickers(hash=10),
            types.MessagesFavedStickers(hash=11, packs=(), stickers=(sticker,)),
        )
    elif route == "recent":
        cache.observe(
            functions.MessagesGetRecentStickers(hash=12),
            types.MessagesRecentStickers(hash=13, packs=(), stickers=(sticker,), dates=(1,)),
        )
    elif route == "featured":
        covered = types.StickerSetFullCovered(set=group, packs=(), keywords=(), documents=(_document(),))
        cache.observe(
            functions.MessagesGetFeaturedStickers(hash=0),
            types.MessagesFeaturedStickers(hash=4, count=1, sets=(covered,), unread=()),
        )
    else:
        first = types.InputStickeredMediaPhoto(id=types.InputPhoto(id=1, access_hash=2, file_reference=b"ref"))
        cache.observe(
            functions.MessagesGetAttachedStickers(media=first),
            (types.StickerSetMultiCovered(set=group, covers=(_document(),)),),
        )
    _check_lookup(
        cache,
        functions.MessagesGetStickerSet(stickerset=target, hash=0),
        types.MessagesStickerSet(set=group, packs=(), keywords=(), documents=(_document(b"new"),)),
    )


@pytest.mark.parametrize("route", ["app", "previews", "info", "added", "menu"])
def test_bot_media_only_reads_metadata_and_preserves_preview_language(route: str) -> None:
    cache = FileReferenceCache()
    owner = types.InputUser(user_id=8, access_hash=-777)
    expected: object

    def response(reference: bytes) -> object:
        if route == "app":
            app = types.BotApp(
                id=12,
                access_hash=-38,
                short_name="mini",
                title="",
                description="",
                photo=_photo(),
                document=_document(reference),
                hash=9,
            )
            return types.MessagesBotApp(app=app, request_write_access=True)
        if route == "menu":
            icon = types.AttachMenuBotIcon(name="android_static", icon=_document(reference))
            bot = types.AttachMenuBot(bot_id=8, short_name="menu", icons=(icon,))
            return (
                types.AttachMenuBots(bots=(bot,), users=(), hash=1)
                if reference == b"old"
                else types.AttachMenuBotsBot(bot=bot, users=())
            )
        media = types.BotPreviewMedia(date=1, media=types.MessageMediaDocument(document=_document(reference)))
        if route == "previews":
            return (media,)
        if route == "added" and reference == b"old":
            return media
        return types.BotsPreviewInfo(media=(media,), lang_codes=("fr",))

    if route == "app":
        expected = functions.MessagesGetBotApp(app=types.InputBotAppID(id=12, access_hash=-38), hash=0)
    elif route == "menu":
        expected = functions.MessagesGetAttachMenuBot(bot=owner)
    elif route == "previews":
        expected = functions.BotsGetPreviewMedias(bot=owner)
    else:
        expected = functions.BotsGetPreviewInfo(bot=owner, lang_code="fr")
    original: object = expected
    if route == "added":
        original = functions.BotsAddPreviewMedia(bot=owner, lang_code="fr", media=types.InputMediaEmpty())
    elif route == "menu":
        original = functions.MessagesGetAttachMenuBots(hash=0)
    cache.observe(original, response(b"old"))
    _check_lookup(cache, expected, response(b"new"))


@pytest.mark.parametrize("kind", ["premium", "effects", "reactions", "ringtone"])
def test_global_document_collections_reload_with_a_zero_hash(kind: str) -> None:
    cache = FileReferenceCache()

    def response(reference: bytes) -> object:
        document = _document(reference)
        if kind == "premium":
            return types.HelpPremiumPromo(
                status_text="",
                status_entities=(),
                video_sections=("test",),
                videos=(document,),
                period_options=(),
                users=(),
            )
        if kind == "effects":
            return types.MessagesAvailableEffects(hash=123, effects=(), documents=(document,))
        if kind == "ringtone":
            return (
                types.AccountSavedRingtoneConverted(document=document)
                if reference == b"old"
                else types.AccountSavedRingtones(hash=1, ringtones=(document,))
            )
        other = _document(identifier=33)
        reaction = types.AvailableReaction(
            reaction="!",
            title="test",
            static_icon=other,
            appear_animation=other,
            select_animation=other,
            activate_animation=other,
            effect_animation=other,
            around_animation=other,
            center_icon=document,
        )
        return types.MessagesAvailableReactions(hash=123, reactions=(reaction,))

    expected = {
        "premium": functions.HelpGetPremiumPromo(),
        "effects": functions.MessagesGetAvailableEffects(hash=0),
        "reactions": functions.MessagesGetAvailableReactions(hash=0),
        "ringtone": functions.AccountGetSavedRingtones(hash=0),
    }[kind]
    cache.observe(None, response(b"old"))
    _check_lookup(cache, expected, response(b"new"))


def _group_info(kind: str, reference: bytes, *, number: int = 8, restricted: bool = False) -> types.MessagesChatFull:
    photo = _photo(reference)
    info: object
    if kind == "chat":
        info = types.ChatFull(
            id=number,
            about="",
            participants=types.ChatParticipantsForbidden(chat_id=number),
            notify_settings=types.PeerNotifySettings(),
            chat_photo=photo,
        )
    elif kind == "community":
        info = types.CommunityFull(id=number, about="", linked_peers=(), chat_photo=photo)
    else:
        info = types.ChannelFull(
            id=number,
            about="",
            read_inbox_max_id=0,
            read_outbox_max_id=0,
            unread_count=0,
            chat_photo=photo,
            notify_settings=types.PeerNotifySettings(),
            bot_info=(),
            pts=3,
        )
    chats = (
        (types.Channel(id=number, title="", photo=types.ChatPhotoEmpty(), date=1, noforwards=True),)
        if restricted
        else ()
    )
    return types.MessagesChatFull(full_chat=info, chats=chats, users=())


@pytest.mark.parametrize("kind", ["chat", "channel", "community"])
def test_full_group_photo_requires_both_the_original_peer_and_full_constructor(kind: str) -> None:
    cache = FileReferenceCache()
    request = (
        functions.MessagesGetFullChat(chat_id=8)
        if kind == "chat"
        else functions.ChannelsGetFullChannel(channel=types.InputChannel(channel_id=8, access_hash=-777))
    )
    cache.observe(request, _group_info(kind, b"old"))
    selected = types.InputPhotoFileLocation(id=17, access_hash=-22, file_reference=b"old", thumb_size="m")
    for different in (
        _group_info(kind, b"wrong", number=19),
        _group_info("community" if kind != "community" else "channel", b"wrong"),
    ):
        replies = _Replies(cache, different)
        assert asyncio.run(_refresh(cache, replies, location=selected)) is selected
        assert replies.requests == [request]
    _check_lookup(cache, request, _group_info(kind, b"new"), photo=True)


def test_protected_group_info_does_not_contribute_standalone_assets() -> None:
    cache = FileReferenceCache()
    cache.observe(None, _group_info("channel", b"secret", restricted=True))
    selected = types.InputPhotoFileLocation(id=17, access_hash=-22, file_reference=b"old", thumb_size="m")
    assert asyncio.run(_refresh(cache, _Replies(cache), location=selected)) is selected


@pytest.mark.parametrize("context", ["songs", "user", "botInfo", "intro"])
def test_full_profiles_and_saved_music_use_their_own_read_requests(context: str) -> None:
    cache = FileReferenceCache()
    owner = types.InputUser(user_id=8, access_hash=-777)

    def full(reference: bytes) -> types.UsersUserFull:
        document = _document(reference)
        user = types.UserFull(
            id=8,
            settings=types.PeerSettings(),
            notify_settings=types.PeerNotifySettings(),
            common_chats_count=0,
            saved_music=document if context == "user" else None,
            bot_info=types.BotInfo(user_id=8, description_document=document) if context == "botInfo" else None,
            business_intro=types.BusinessIntro(title="test", description="", sticker=document)
            if context == "intro"
            else None,
        )
        return types.UsersUserFull(full_user=user, chats=(), users=())

    if context == "songs":
        cache.observe(
            functions.UsersGetSavedMusic(id=owner, offset=0, limit=1, hash=0),
            types.UsersSavedMusic(count=1, documents=(_document(),)),
        )
    else:
        cache.observe(functions.UsersGetFullUser(id=owner), full(b"old"))
    if context in {"songs", "user"}:
        expected = functions.UsersGetSavedMusicByID(
            id=owner, documents=(types.InputDocument(id=17, access_hash=-22, file_reference=b""),)
        )
        _check_lookup(cache, expected, types.UsersSavedMusic(count=1, documents=(_document(b"new"),)))
    else:
        _check_lookup(cache, functions.UsersGetFullUser(id=owner), full(b"new"))


def test_new_profile_photo_is_renewed_with_a_read_only_gallery_lookup() -> None:
    cache = FileReferenceCache()
    cache.observe(functions.PhotosUploadProfilePhoto(), types.PhotosPhoto(photo=_photo(), users=()))
    _check_lookup(
        cache,
        functions.PhotosGetUserPhotos(user_id=types.InputUserSelf(), offset=-1, max_id=17, limit=1),
        types.PhotosPhotos(photos=(_photo(b"new"),), users=()),
        photo=True,
    )


@pytest.mark.parametrize("context", ["albums", "created"])
def test_story_album_icons_require_the_original_album(context: str) -> None:
    cache = FileReferenceCache()
    owner = types.InputPeerChannel(channel_id=8, access_hash=-777)
    original = types.StoryAlbum(album_id=5, title="album", icon_video=_document())
    if context == "created":
        cache.observe(functions.StoriesCreateAlbum(peer=owner, title="album", stories=(1,)), original)
    else:
        cache.observe(
            functions.StoriesGetAlbums(peer=owner, hash=123), types.StoriesAlbums(hash=99, albums=(original,))
        )
    wrong = types.StoryAlbum(album_id=7, title="other", icon_video=_document(b"wrong"))
    good = types.StoryAlbum(album_id=5, title="album", icon_video=_document(b"new"))
    _check_lookup(
        cache, functions.StoriesGetAlbums(peer=owner, hash=0), types.StoriesAlbums(hash=40, albums=(wrong, good))
    )


def _template(
    reference: bytes, *, number: int = 5, protected: bool = False, welcome: bool = True
) -> types.EphemeralMessage:
    return types.EphemeralMessage(
        id=number,
        date=1,
        from_id=types.PeerUser(user_id=8),
        peer_id=types.PeerChannel(channel_id=10),
        receiver_id=9,
        message="",
        media=types.MessageMediaDocument(document=_document(reference)),
        welcome_template=welcome,
        noforwards=protected,
    )


def test_explicit_welcome_templates_only_use_the_original_collection_and_message() -> None:
    cache = FileReferenceCache()
    owner = types.InputPeerChannel(channel_id=10, access_hash=-777)
    request = functions.EphemeralGetWelcomeMessages(peer=owner, hash=123)
    cache.observe_update(types.UpdateNewEphemeralMessage(message=_template(b"private")))
    cache.observe(
        request,
        types.EphemeralWelcomeMessages(
            hash=111, messages=(_template(b"private", welcome=False), _template(b"secret", protected=True))
        ),
    )
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()
    cache.observe(request, types.EphemeralWelcomeMessages(hash=123, messages=(_template(b"old"),)))
    _check_lookup(
        cache,
        functions.EphemeralGetWelcomeMessages(peer=owner, hash=0),
        types.EphemeralWelcomeMessages(hash=150, messages=(_template(b"wrong", number=8), _template(b"new"))),
    )


@pytest.mark.parametrize("route", ["found", "public", "webpage"])
def test_story_lists_and_webpage_attributes_use_the_story_owner_without_replaying_searches(route: str) -> None:
    cache = FileReferenceCache()

    def story(reference: bytes) -> types.StoryItem:
        return types.StoryItem(
            id=99, date=1, expire_date=10, media=types.MessageMediaDocument(document=_document(reference))
        )

    parent = types.PeerChannel(channel_id=12)
    target = types.InputPeerChannel(channel_id=12, access_hash=-777)
    old = story(b"old")
    if route == "found":
        cache.observe(
            None,
            types.StoriesFoundStories(count=1, stories=(types.FoundStory(peer=parent, story=old),), users=(), chats=()),
        )
    elif route == "public":
        cache.observe(
            None,
            types.StatsPublicForwards(
                count=1, forwards=(types.PublicForwardStory(peer=parent, story=old),), users=(), chats=()
            ),
        )
    else:
        page = types.WebPage(
            id=1,
            url="https://example.com",
            display_url="example.com",
            hash=7,
            attributes=(types.WebPageAttributeStory(peer=parent, id=99, story=old),),
        )
        cache.observe_update(_message(media=types.MessageMediaWebPage(webpage=page)))
    _check_lookup(
        cache,
        functions.StoriesGetStoriesByID(peer=target, id=(99,)),
        types.StoriesStories(count=1, stories=(story(b"new"),), users=(), chats=()),
    )


@pytest.mark.parametrize("route", ["rich", "page", "answer", "solution", "attached", "game"])
def test_nested_documents_are_located_from_message_ids_only(route: str) -> None:
    cache = FileReferenceCache()

    def message(reference: bytes) -> types.Message:
        document = _document(reference)
        if route == "rich":
            return types.Message(
                id=5,
                date=1,
                message="",
                peer_id=types.PeerUser(user_id=8),
                rich_message=types.RichMessage(blocks=(), photos=(), documents=(document,)),
            )
        if route == "page":
            page = types.Page(url="https://example.com", blocks=(), photos=(), documents=(document,))
            return _message(
                media=types.MessageMediaWebPage(
                    webpage=types.WebPage(id=8, url=page.url, display_url="example.com", hash=5, cached_page=page)
                )
            )
        if route == "game":
            return _message(
                media=types.MessageMediaGame(
                    game=types.Game(
                        id=8,
                        access_hash=44,
                        short_name="test",
                        title="game",
                        description="",
                        photo=_photo(),
                        document=document,
                    )
                )
            )
        text = types.TextWithEntities(text="test", entities=())
        media = types.MessageMediaDocument(document=document)
        answer = types.PollAnswer(text=text, option=b"1", media=media if route == "answer" else None)
        poll = types.Poll(id=5, question=text, answers=(answer,), hash=77)
        results = types.PollResults(solution_media=media if route == "solution" else None)
        return _message(
            media=types.MessageMediaPoll(
                poll=poll, results=results, attached_media=media if route == "attached" else None
            )
        )

    cache.observe(None, _messages(message(b"old")))
    _check_lookup(cache, functions.MessagesGetMessages(id=(types.InputMessageID(id=5),)), _messages(message(b"new")))


def test_sensitive_contexts_never_seed_an_automatic_lookup() -> None:
    cache = FileReferenceCache()
    peer = types.PeerChannel(channel_id=8)
    owner = types.InputPeerChannel(channel_id=8, access_hash=-777)
    page = types.WebPage(
        id=8,
        url="https://example.com/private?value=redacted",
        display_url="example.com",
        hash=5,
        document=_document(b"private"),
    )
    cache.observe(
        functions.MessagesGetWebPage(url=page.url, hash=0), types.MessagesWebPage(webpage=page, chats=(), users=())
    )
    event = types.ChannelAdminLogEvent(
        id=6,
        date=1,
        user_id=22,
        action=types.ChannelAdminLogEventActionDeleteMessage(message=_message(b"deleted", peer=peer)),
    )
    cache.observe(
        functions.ChannelsGetAdminLog(
            channel=types.InputChannel(channel_id=8, access_hash=-777), q="", max_id=0, min_id=0, limit=1
        ),
        types.ChannelsAdminLogResults(events=(event,), chats=(), users=()),
    )
    paid = types.MessageMediaDocument(document=_document(b"paid"))
    extended = (types.MessageExtendedMedia(media=paid),)
    cache.observe_update(types.UpdateMessageExtendedMedia(peer=peer, msg_id=6, extended_media=extended))
    cache.observe_update(
        _message(peer=peer, media=types.MessageMediaPaidMedia(stars_amount=1, extended_media=extended))
    )
    balance = types.StarsAmount(amount=10, nanos=0)
    transaction = types.StarsTransaction(
        id="transaction", date=1, amount=balance, peer=types.StarsTransactionPeer(peer=peer), extended_media=(paid,)
    )
    cache.observe(
        functions.PaymentsGetStarsTransactionsByID(peer=owner, id=(types.InputStarsTransaction(id="transaction"),)),
        types.PaymentsStarsStatus(balance=balance, history=(transaction,), chats=(), users=()),
    )
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()
    original = input_media_from_file_id(encode_file_id(_document()))
    assert asyncio.run(cache.refresh_media(original, _Replies(cache), _resolve)) is original


def test_catalog_response_requires_both_file_and_collection_identity() -> None:
    cache = FileReferenceCache()
    cache.observe(None, _wallpaper(b"old"))
    for wrong in (
        _wallpaper(b"mismatch", number=78),
        types.WallPaper(id=77, access_hash=-91, document=_document(b"wrong-id", identifier=18), slug="test"),
    ):
        replies = _Replies(cache, wrong)
        assert asyncio.run(_refresh(cache, replies)) == _location()
        assert len(replies.requests) == 1
    _check_lookup(
        cache, functions.AccountGetWallPaper(wallpaper=types.InputWallPaper(id=77, access_hash=-91)), _wallpaper(b"new")
    )


def test_unrelated_vectors_and_timed_bot_previews_do_not_create_catalog_origins() -> None:
    cache = FileReferenceCache()
    owner = types.InputUser(user_id=8, access_hash=-777)
    cache.observe(functions.UsersGetUsers(id=(owner,)), (_wallpaper(b"wrong-method"),))
    preview = types.BotPreviewMedia(
        date=1, media=types.MessageMediaDocument(document=_document(b"timed"), ttl_seconds=9)
    )
    cache.observe(functions.BotsGetPreviewMedias(bot=owner), (preview,))
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


def test_removed_protected_attachment_cannot_be_replaced_from_an_alternate_message() -> None:
    cache = FileReferenceCache()
    cache.observe(None, _messages(_message(number=4), _message()))
    removed = types.Message(id=5, peer_id=types.PeerUser(user_id=8), date=2, message="", noforwards=True)
    replies = _Replies(cache, _messages(removed))
    with pytest.raises(MediaDownloadError, match="protected"):
        asyncio.run(_refresh(cache, replies))
    assert len(replies.requests) == 1
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


@pytest.mark.parametrize("route", ["feed", "grouped", "forward", "last"])
def test_message_envelopes_use_the_containing_message_for_reference_renewal(route: str) -> None:
    cache = FileReferenceCache()
    parent = types.PeerChannel(channel_id=8)
    message = _message(peer=parent)
    if route == "feed":
        cache.observe(
            None,
            types.FeedFeedMessages(settings=types.FeedSettings(filter_ids=()), messages=(message,), chats=(), users=()),
        )
    elif route == "grouped":
        cache.observe(
            None, types.FeedForYouFeed(items=(types.FeedItemMessageGroup(messages=(message,)),), chats=(), users=())
        )
    elif route == "forward":
        cache.observe(
            None,
            types.StatsPublicForwards(
                count=1, forwards=(types.PublicForwardMessage(message=message),), chats=(), users=()
            ),
        )
    else:
        cache.observe_update(types.UpdateChannelTooLong(channel_id=8, last_message=message))
    _check_lookup(
        cache,
        functions.ChannelsGetMessages(
            channel=types.InputChannel(channel_id=8, access_hash=-777), id=(types.InputMessageID(id=5),)
        ),
        _messages(_message(b"new", peer=parent)),
    )


def _preview(
    document: object | None = None, *, page_id: int = 6, url: str = "https://example.test/preview"
) -> types.WebPage:
    return types.WebPage(id=page_id, url=url, display_url="example.test", hash=7, document=document or _document())


def _preview_result(document: object | None = None, **kwargs: Any) -> types.MessagesWebPage:
    return types.MessagesWebPage(webpage=_preview(document, **kwargs), chats=(), users=())


def _paid_message(*items: object, protected: bool = False) -> types.Message:
    return _message(
        peer=types.PeerChannel(channel_id=8),
        protected=protected,
        media=types.MessageMediaPaidMedia(
            stars_amount=1,
            extended_media=items
            or (types.MessageExtendedMedia(media=types.MessageMediaDocument(document=_document())),),
        ),
    )


def _paid_update(
    *, message_id: int = 5, channel_id: int = 8, media: object | None = None
) -> types.UpdateMessageExtendedMedia:
    part = types.MessageExtendedMedia(media=media or types.MessageMediaDocument(document=_document(b"new")))
    return types.UpdateMessageExtendedMedia(
        peer=types.PeerChannel(channel_id=channel_id), msg_id=message_id, extended_media=(part,)
    )


def _admin_request(**kwargs: Any) -> functions.ChannelsGetAdminLog:
    args: dict[str, Any] = {
        "channel": types.InputChannel(channel_id=8, access_hash=-777),
        "q": "",
        "max_id": 6,
        "min_id": 6,
        "limit": 1,
    }
    return functions.ChannelsGetAdminLog(**{**args, **kwargs})


def _admin_result(
    action: object, *, event_id: int = 6, chats: tuple[object, ...] = ()
) -> types.ChannelsAdminLogResults:
    event = types.ChannelAdminLogEvent(id=event_id, date=1, user_id=9, action=action)
    return types.ChannelsAdminLogResults(events=(event,), chats=chats, users=())


def _transaction_request(*, refund: bool = False, ton: bool = False) -> functions.PaymentsGetStarsTransactionsByID:
    return functions.PaymentsGetStarsTransactionsByID(
        peer=types.InputPeerSelf(), id=(types.InputStarsTransaction(id="tx", refund=refund),), ton=ton
    )


def _transaction_result(
    *, transaction_id: str = "tx", chats: tuple[object, ...] = (), **kwargs: Any
) -> types.PaymentsStarsStatus:
    balance = types.StarsAmount(amount=10, nanos=0)
    transaction = types.StarsTransaction(
        id=transaction_id,
        date=1,
        amount=balance,
        peer=types.StarsTransactionPeer(peer=types.PeerChannel(channel_id=8)),
        extended_media=(types.MessageMediaDocument(document=_document(b"new")),),
        **kwargs,
    )
    return types.PaymentsStarsStatus(balance=balance, history=(transaction,), chats=chats, users=())


def _protected_channel() -> types.Channel:
    return types.Channel(id=8, title="channel", photo=types.ChatPhotoEmpty(), date=1, noforwards=True)


def test_webpage_read_only_occurs_after_expiration_and_never_seeds_automatic_reuse() -> None:
    async def scenario() -> None:
        cache = FileReferenceCache()
        page = _preview()
        original_url = page.url
        replies = _Replies(cache, _preview_result(_document(b"new")))
        refresh = cache.explicit_refresher(page, replies, _resolve)
        owner = weakref.ref(page)
        document = weakref.ref(page.document)
        del page
        gc.collect()
        assert owner() is document() is None
        assert original_url not in repr(refresh)
        assert not replies.requests
        calls = []

        async def download(request: Any, **_kwargs: Any) -> object:
            assert isinstance(request, functions.UploadGetFile)
            calls.append(request.location)
            if request.location == _location():
                raise BadRequest("FILE_REFERENCE_EXPIRED")
            return types.UploadFile(type=types.StorageFileUnknown(), mtime=1, bytes=b"ok")

        result = await download_file(download, _location(), total_size=2, file_reference_refresher=refresh)
        assert result.data == b"ok"
        assert result.raw_location == _location(b"new")
        assert calls == [_location(), _location(b"new")]
        assert await refresh(_location()) == _location()
        assert replies.requests == [functions.MessagesGetWebPage(url=original_url, hash=0)]
        assert await _refresh(cache, _Replies(cache)) == _location()
        original = input_media_from_file_id(encode_file_id(_document()))
        assert await cache.refresh_media(original, _Replies(cache), _resolve) is original

    asyncio.run(scenario())


@pytest.mark.parametrize(
    "reply",
    [
        _preview_result(_document(b"new"), page_id=11),
        _preview_result(_document(b"new"), url="https://example.test/another"),
        _preview_result(_document(b"new", identifier=18)),
        _preview_result(_document(b"new", access_hash=-23)),
        types.MessagesWebPage(
            webpage=types.WebPage(
                id=6, url="https://example.test/preview", display_url="", hash=0, photo=_photo(b"new")
            ),
            users=(),
            chats=(),
        ),
        _preview_result(_document(b"")),
        _preview_result(_document(b"x" * (MAX_FILE_REFERENCE_LENGTH + 1))),
        _preview_result(_document(b"old")),
        _messages(_message(b"new")),
        BadRequest("WC_CONVERT_URL_INVALID"),
        NotFound(),
    ],
)
def test_explicit_miss_returns_the_original_location_and_cannot_replay(reply: object) -> None:
    cache = FileReferenceCache()
    replies = _Replies(cache, reply)
    refresh = cache.explicit_refresher(_preview(), replies, _resolve)
    location = _location()
    assert asyncio.run(refresh(location)) is location
    assert asyncio.run(refresh(location)) is location
    assert len(replies.requests) == 1
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


@pytest.mark.parametrize("action", ["pinned", "edited", "deleted", "sent", "stopped", "photo", "wallpaper"])
def test_admin_event_renews_only_its_original_channel_and_event(action: str) -> None:
    cache = FileReferenceCache()
    channel = types.PeerChannel(channel_id=8)
    message = _message(b"new", peer=channel)
    actions = {
        "pinned": types.ChannelAdminLogEventActionUpdatePinned(message=message),
        "edited": types.ChannelAdminLogEventActionEditMessage(prev_message=message, new_message=_message(peer=channel)),
        "deleted": types.ChannelAdminLogEventActionDeleteMessage(message=message),
        "sent": types.ChannelAdminLogEventActionSendMessage(message=message),
        "stopped": types.ChannelAdminLogEventActionStopPoll(message=message),
        "photo": types.ChannelAdminLogEventActionChangePhoto(
            prev_photo=_photo(b"new"), new_photo=types.PhotoEmpty(id=9)
        ),
        "wallpaper": types.ChannelAdminLogEventActionChangeWallpaper(
            prev_value=_wallpaper(b"new"), new_value=_wallpaper(b"old")
        ),
    }
    source = _admin_request()
    reply = _admin_result(actions[action])
    replies = _Replies(cache, type(reply).deserialize(reply.serialize()))
    refresh = cache.explicit_refresher(source, replies, _resolve)
    if action == "photo":
        old = types.InputPhotoFileLocation(id=17, access_hash=-22, file_reference=b"old", thumb_size="x")
        assert asyncio.run(refresh(old)) == types.InputPhotoFileLocation(
            id=17, access_hash=-22, file_reference=b"new", thumb_size="x"
        )
    else:
        assert asyncio.run(refresh(_location())) == _location(b"new")
    assert replies.requests == [source]
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


@pytest.mark.parametrize("event_id, channel_id", [(7, 8), (6, 9)])
def test_wrong_admin_event_or_channel_cannot_substitute_an_attachment(event_id: int, channel_id: int) -> None:
    cache = FileReferenceCache()
    message = _message(b"new", peer=types.PeerChannel(channel_id=channel_id))
    reply = _admin_result(types.ChannelAdminLogEventActionDeleteMessage(message=message), event_id=event_id)
    refresh = cache.explicit_refresher(_admin_request(), _Replies(cache, reply), _resolve)
    assert asyncio.run(refresh(_location())) == _location()


@pytest.mark.parametrize("refund, ton", [(False, False), (True, False), (False, True), (True, True)])
def test_explicit_transaction_read_preserves_owner_id_currency_and_refund(refund: bool, ton: bool) -> None:
    cache = FileReferenceCache()
    source = _transaction_request(refund=refund, ton=ton)
    result = _transaction_result(refund=refund)
    replies = _Replies(cache, type(result).deserialize(result.serialize()))
    refresh = cache.explicit_refresher(source, replies, _resolve)
    assert asyncio.run(refresh(_location())) == _location(b"new")
    assert replies.requests == [source]
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


@pytest.mark.parametrize(
    "reply",
    [
        _transaction_result(transaction_id="other"),
        _transaction_result(refund=True),
        _transaction_result(pending=True),
        _transaction_result(failed=True),
        types.PaymentsStarsStatus(balance=types.StarsAmount(amount=1, nanos=0), users=(), chats=()),
    ],
)
def test_transaction_history_must_contain_the_exact_completed_transaction(reply: object) -> None:
    cache = FileReferenceCache()
    refresh = cache.explicit_refresher(_transaction_request(), _Replies(cache, reply), _resolve)
    assert asyncio.run(refresh(_location())) == _location()


@pytest.mark.parametrize("envelope", ["updates", "combined", "short"])
def test_revealed_paid_media_uses_only_its_own_message_and_peer(envelope: str) -> None:
    cache = FileReferenceCache()
    updates = (_paid_update(message_id=7), _paid_update(channel_id=9), _paid_update())
    response: Any
    if envelope == "short":
        response = types.UpdateShort(update=_paid_update(), date=1)
    elif envelope == "combined":
        response = types.UpdatesCombined(updates=updates, users=(), chats=(), date=1, seq_start=1, seq=1)
    else:
        response = types.Updates(updates=updates, users=(), chats=(), date=1, seq=1)
    replies = _Replies(cache, type(response).deserialize(response.serialize()))
    source = _paid_message()
    owner = weakref.ref(source)
    refresh = cache.explicit_refresher(source, replies, _resolve)
    del source
    gc.collect()
    assert owner() is None
    assert asyncio.run(refresh(_location())) == _location(b"new")
    expected = functions.MessagesGetExtendedMedia(peer=types.InputPeerChannel(channel_id=8, access_hash=-777), id=(5,))
    assert replies.requests == [expected]
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


@pytest.mark.parametrize(
    "update",
    [
        _paid_update(message_id=7),
        _paid_update(channel_id=9),
        types.UpdateMessageExtendedMedia(
            peer=types.PeerChannel(channel_id=8), msg_id=5, extended_media=(types.MessageExtendedMediaPreview(),)
        ),
    ],
)
def test_nonmatching_paid_updates_never_supply_file_references(update: object) -> None:
    cache = FileReferenceCache()
    reply = types.UpdateShort(update=update, date=1)
    refresh = cache.explicit_refresher(_paid_message(), _Replies(cache, reply), _resolve)
    assert asyncio.run(refresh(_location())) == _location()


@pytest.mark.parametrize(
    "source",
    [
        _preview(url="https://example.test/" + "🌐" * 2048),
        _preview(url="file:///not-a-telegram-preview"),
        _message(),
        _paid_message(types.MessageExtendedMediaPreview()),
        _paid_message(
            types.MessageExtendedMedia(media=types.MessageMediaDocument(document=_document())),
            types.MessageExtendedMediaPreview(),
        ),
        _admin_request(q="broad"),
        _admin_request(limit=2),
        _admin_request(min_id=5),
        _admin_request(min_id=0, max_id=0),
        _admin_request(admins=(types.InputUserSelf(),)),
        _admin_request(events_filter=types.ChannelAdminLogEventsFilter()),
        functions.PaymentsGetStarsTransactionsByID(peer=types.InputPeerSelf(), id=()),
        functions.PaymentsGetStarsTransactionsByID(
            peer=types.InputPeerSelf(),
            id=(types.InputStarsTransaction(id="one"), types.InputStarsTransaction(id="two")),
        ),
        functions.PaymentsGetStarsTransactionsByID(
            peer=types.InputPeerSelf(), id=(types.InputStarsTransaction(id="x" * 513),)
        ),
        functions.PaymentsGetStarsTransactionsByID(
            peer=types.InputPeerEmpty(), id=(types.InputStarsTransaction(id="tx"),)
        ),
    ],
)
def test_broad_or_unrevealed_sources_are_rejected_without_reads(source: Any) -> None:
    cache = FileReferenceCache()
    with pytest.raises(ValueError):
        cache.explicit_refresher(source, _Replies(cache), _resolve)


@pytest.mark.parametrize("source", [_preview(), _paid_message()])
def test_explicit_page_and_paid_lookups_require_an_original_file_match_before_contacting_telegram(source: Any) -> None:
    cache = FileReferenceCache()
    for location in (
        _location(identifier=18),
        types.InputPhotoFileLocation(id=17, access_hash=-22, file_reference=b"old", thumb_size="x"),
    ):
        refresh = cache.explicit_refresher(source, _Replies(cache), _resolve)
        assert asyncio.run(refresh(location)) is location


def test_explicit_refresher_rejects_unrelated_requests_and_ineligible_file_location_types() -> None:
    cache = FileReferenceCache()
    with pytest.raises(TypeError):
        unsupported: Any = functions.MessagesGetExtendedMedia(peer=types.InputPeerSelf(), id=(5,))
        cache.explicit_refresher(unsupported, _Replies(cache), _resolve)
    refresh = cache.explicit_refresher(_admin_request(), _Replies(cache), _resolve)
    with pytest.raises(TypeError):
        asyncio.run(refresh(types.InputDocument(id=17, access_hash=-22, file_reference=b"old")))


@pytest.mark.parametrize("step", ["before", "resolve", "request"])
def test_explicit_paid_media_cannot_be_read_after_login_change(step: str) -> None:
    async def scenario() -> None:
        cache = FileReferenceCache()

        async def resolve(peer: Peer) -> Peer:
            assert step != "before"
            if step == "resolve":
                cache.clear()
            return await _resolve(peer)

        async def invoke(_request: object) -> object:
            assert step == "request"
            cache.clear()
            return types.UpdateShort(update=_paid_update(), date=1)

        refresh = cache.explicit_refresher(_paid_message(), invoke, resolve)
        if step == "before":
            cache.clear()
        with pytest.raises(ConnectionError, match="login changed"):
            await refresh(_location())

    asyncio.run(scenario())


@pytest.mark.parametrize("route", ["paid", "admin", "transaction"])
def test_explicit_lookup_honors_channel_protection_from_the_reply(route: str) -> None:
    cache = FileReferenceCache()
    chats = (_protected_channel(),)
    source: Any
    result: Any
    if route == "paid":
        source = _paid_message()
        result = types.Updates(updates=(_paid_update(),), users=(), chats=chats, date=1, seq=1)
    elif route == "admin":
        source = _admin_request()
        result = _admin_result(
            types.ChannelAdminLogEventActionChangePhoto(prev_photo=_photo(), new_photo=_photo(b"new")), chats=chats
        )
    else:
        source = _transaction_request()
        result = _transaction_result(chats=chats)
    refresh = cache.explicit_refresher(source, _Replies(cache, result), _resolve)
    with pytest.raises(MediaDownloadError, match="protected"):
        asyncio.run(refresh(_location()))


def test_explicit_refresher_stops_on_protected_media_or_inflight_revocation() -> None:
    cache = FileReferenceCache()
    timed = types.MessageMediaDocument(document=_document(), ttl_seconds=1)
    for source in (_paid_message(protected=True), _paid_message(types.MessageExtendedMedia(media=timed))):
        with pytest.raises(MediaDownloadError, match="protected"):
            cache.explicit_refresher(source, _Replies(cache), _resolve)
    for reply in (types.UpdateShort(update=_paid_update(media=timed), date=1), Forbidden("CHAT_FORWARDS_RESTRICTED")):
        refresh = cache.explicit_refresher(_paid_message(), _Replies(cache, reply), _resolve)
        with pytest.raises(MediaDownloadError, match="protected"):
            asyncio.run(refresh(_location()))
    refresh = cache.explicit_refresher(_admin_request(), _Replies(cache), _resolve)
    cache.observe_chats((_protected_channel(),))
    with pytest.raises(MediaDownloadError, match="protected"):
        asyncio.run(refresh(_location()))
    with pytest.raises(MediaDownloadError, match="protected"):
        cache.explicit_refresher(_paid_message(), _Replies(cache), _resolve)


def test_explicit_callback_cannot_be_replayed_during_a_lookup_or_after_cancellation() -> None:
    async def scenario() -> None:
        cache = FileReferenceCache()
        entered = asyncio.Event()

        async def invoke(_request: object) -> object:
            assert not entered.is_set()
            entered.set()
            await asyncio.Event().wait()
            raise AssertionError("unreachable")

        refresh = cache.explicit_refresher(_transaction_request(), invoke, _resolve)
        active = asyncio.create_task(refresh(_location()))
        await entered.wait()
        assert await refresh(_location()) == _location()
        active.cancel()
        with pytest.raises(asyncio.CancelledError):
            await active
        assert await refresh(_location()) == _location()

    asyncio.run(scenario())


@pytest.mark.parametrize("route", ["webpage", "paid", "admin", "transaction"])
def test_client_explicit_getters_cannot_create_reusable_origins(route: str, monkeypatch: pytest.MonkeyPatch) -> None:
    async def scenario() -> None:
        client = Client(ClientConfig(api_id=1, api_hash="hash", session_storage=InMemorySessionStorage()))
        monkeypatch.setattr(client._peer_cache, "resolve_peer", _resolve)
        source: FileReferenceSource
        expected: object
        reply: Any
        if route == "webpage":
            source = _preview()
            expected = functions.MessagesGetWebPage(url=source.url, hash=0)
            reply = _preview_result(_document(b"new"))
        elif route == "paid":
            source = _paid_message()
            expected = functions.MessagesGetExtendedMedia(
                peer=types.InputPeerChannel(channel_id=8, access_hash=-777), id=(5,)
            )
            reply = types.UpdateShort(update=_paid_update(), date=1)
        elif route == "admin":
            source = expected = _admin_request()
            reply = _admin_result(
                types.ChannelAdminLogEventActionDeleteMessage(
                    message=_message(b"new", peer=types.PeerChannel(channel_id=8))
                )
            )
        else:
            source = expected = _transaction_request()
            reply = _transaction_result()

        class Sender:
            is_connected = True
            connection_initialized = True
            calls = 0

            async def request(self, request: object, **_kwargs: Any) -> object:
                assert isinstance(request, TLRequest)
                assert type(request).deserialize(request.serialize()) == expected
                self.calls += 1
                return type(reply).deserialize(reply.serialize())

            async def disconnect(self) -> None:
                self.is_connected = False

        sender = Sender()
        monkeypatch.setattr(client, "_sender", sender)
        async with client:
            callback: AsyncFileReferenceRefresher = client.file_reference_refresher(source)
            assert sender.calls == 0
            assert await callback(_location()) == _location(b"new")
            assert await callback(_location()) == _location()
            assert client._message_file_reference_refresher(_location()) is None
            assert sender.calls == 1
            await client.invoke(expected)
            assert client._message_file_reference_refresher(_location()) is None
            assert sender.calls == 2
            unused = client.file_reference_refresher(source)
        with pytest.raises(ConnectionError, match="login changed"):
            await unused(_location())
        assert sender.calls == 2

    asyncio.run(scenario())


def test_custom_emoji_lookup_cannot_register_a_sticker_source_or_replace_an_existing_reference() -> None:
    cache = FileReferenceCache()
    target = types.InputStickerSetID(id=99, access_hash=-44)
    sticker = _document(b"ephemeral", attributes=(types.DocumentAttributeCustomEmoji(alt="!", stickerset=target),))
    request = functions.MessagesGetCustomEmojiDocuments(document_id=(17, 18))
    cache.observe(request, (sticker, _document(identifier=18)))
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()
    assert asyncio.run(_refresh(cache, _Replies(cache), location=_location(identifier=18))) == _location(identifier=18)
    cache.observe_update(_message(b"committed"))
    cache.observe(request, (sticker,))
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location(b"committed")


def _poll_update(
    reference: bytes, route: str, *, peer: object | None = None, message_id: int | None = None
) -> types.UpdateMessagePoll:
    attachment = types.MessageMediaDocument(document=_document(reference), ttl_seconds=1 if route == "timed" else None)
    text = types.TextWithEntities(text="question", entities=())
    answer = types.PollAnswer(text=text, option=b"1", media=attachment)
    poll = types.Poll(id=5, question=text, answers=(answer,), hash=77)
    results = types.PollResults(solution_media=attachment if route == "solution" else None)
    return types.UpdateMessagePoll(
        peer=peer,
        msg_id=message_id,
        top_msg_id=9,
        poll_id=7 if route == "wrong-poll" else 5,
        poll=None if route == "solution" else poll,
        results=results,
    )


@pytest.mark.parametrize("route", ["answer", "solution"])
def test_committed_poll_media_renews_from_message_id_instead_of_poll_or_topic_id(route: str) -> None:
    cache = FileReferenceCache()
    peer = types.PeerChannel(channel_id=8)
    update = _poll_update(b"old", route, peer=peer, message_id=22)
    cache.observe_update(update)
    refreshed = _poll_update(b"new", route, peer=peer, message_id=22)
    message = _message(
        peer=peer,
        number=22,
        media=types.MessageMediaPoll(
            poll=refreshed.poll or _poll_update(b"old", "answer").poll, results=refreshed.results
        ),
    )
    _check_lookup(
        cache,
        functions.ChannelsGetMessages(
            channel=types.InputChannel(channel_id=8, access_hash=-777), id=(types.InputMessageID(id=22),)
        ),
        _messages(message),
    )


@pytest.mark.parametrize("route", ["missing", "incomplete", "timed", "wrong-poll", "protected", "uncommitted"])
def test_poll_update_requires_a_committed_eligible_message_context(route: str) -> None:
    cache = FileReferenceCache()
    peer = types.PeerChannel(channel_id=8)
    if route == "protected":
        cache.observe_chats((_protected_channel(),))
    update = _poll_update(
        b"old",
        route,
        peer=None if route == "missing" else peer,
        message_id=None if route in {"missing", "incomplete"} else 22,
    )
    if route == "uncommitted":
        cache.observe(None, types.UpdateShort(update=update, date=1))
    else:
        cache.observe_update(update)
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


@pytest.mark.parametrize(
    "route", ["append", "delete", "shared-user", "shared-chat", "shared-channel", "page-wallpaper"]
)
def test_additional_service_and_webpage_attachments_use_the_original_message(route: str) -> None:
    cache = FileReferenceCache()

    def message(reference: bytes) -> object:
        action: Any
        if route == "page-wallpaper":
            settings = types.ThemeSettings(
                base_theme=types.BaseThemeClassic(), accent_color=3, wallpaper=_wallpaper(reference)
            )
            webpage = types.WebPage(
                id=8,
                url="https://example.test",
                display_url="example.test",
                hash=5,
                attributes=(types.WebPageAttributeTheme(settings=settings),),
            )
            return _message(media=types.MessageMediaWebPage(webpage=webpage))
        if route.startswith("shared"):
            shared = {
                "shared-user": types.RequestedPeerUser(user_id=11, photo=_photo(reference)),
                "shared-channel": types.RequestedPeerChannel(channel_id=11, photo=_photo(reference)),
                "shared-chat": types.RequestedPeerChat(chat_id=11, photo=_photo(reference)),
            }
            action = types.MessageActionRequestedPeerSentMe(button_id=6, peers=(shared[route],))
        else:
            text = types.TextWithEntities(text="answer", entities=())
            answer = types.PollAnswer(
                text=text, option=b"a", media=types.MessageMediaDocument(document=_document(reference))
            )
            action = (
                types.MessageActionPollAppendAnswer(answer=answer)
                if route == "append"
                else types.MessageActionPollDeleteAnswer(answer=answer)
            )
        return types.MessageService(id=5, date=1, peer_id=types.PeerUser(user_id=8), action=action)

    cache.observe_update(message(b"old"))
    _check_lookup(
        cache,
        functions.MessagesGetMessages(id=(types.InputMessageID(id=5),)),
        _messages(message(b"new")),
        photo=route.startswith("shared"),
    )


@pytest.mark.parametrize("same_locator", [True, False])
def test_duplicate_sticker_origin_is_tried_once_and_a_different_short_name_remains_available(
    same_locator: bool,
) -> None:
    cache = FileReferenceCache()
    target = types.InputStickerSetID(id=99, access_hash=-44)
    alias = types.InputStickerSetShortName(short_name="test")
    group = types.StickerSet(id=99, access_hash=-44, title="Set", short_name="test", count=1, hash=4)
    sticker = _document(
        attributes=(types.DocumentAttributeCustomEmoji(alt="!", stickerset=target if same_locator else alias),)
    )
    collection = types.MessagesStickerSet(set=group, packs=(), keywords=(), documents=(sticker,))
    lookup = functions.MessagesGetStickerSet(stickerset=target, hash=0)
    cache.observe(lookup, collection)
    if same_locator:
        replies = _Replies(cache, NotFound())
        assert asyncio.run(_refresh(cache, replies)) == _location()
        assert replies.requests == [lookup]
    else:
        fresh = types.MessagesStickerSet(set=group, packs=(), keywords=(), documents=(_document(b"new"),))
        replies = _Replies(cache, NotFound(), fresh)
        assert asyncio.run(_refresh(cache, replies)) == _location(b"new")
        assert replies.requests == [lookup, functions.MessagesGetStickerSet(stickerset=alias, hash=0)]


def test_new_admin_log_restrictions_also_protect_a_previous_unrestricted_attachment() -> None:
    cache = FileReferenceCache()
    peer = types.PeerChannel(channel_id=8)
    action = types.ChannelAdminLogEventActionEditMessage(
        prev_message=_message(b"new", peer=peer), new_message=_message(peer=peer, protected=True)
    )
    refresh = cache.explicit_refresher(_admin_request(), _Replies(cache, _admin_result(action)), _resolve)
    with pytest.raises(MediaDownloadError, match="protected"):
        asyncio.run(refresh(_location()))


def test_explicit_reads_validate_location_bounds_and_retain_no_oversized_page() -> None:
    cache = FileReferenceCache()
    page = types.WebPage(
        id=1,
        url="https://example.test/album",
        display_url="",
        hash=0,
        cached_page=types.Page(url="https://example.test/album", blocks=(), photos=(), documents=(_document(),) * 1025),
    )
    with pytest.raises(ValueError):
        cache.explicit_refresher(page, _Replies(cache), _resolve)
    for source in (_admin_request(min_id=2**63, max_id=2**63), _preview(_document(access_hash=-(2**63) - 1))):
        with pytest.raises(ValueError):
            cache.explicit_refresher(source, _Replies(cache), _resolve)
    for location in (_location(identifier=0), _location(b"a" * (MAX_FILE_REFERENCE_LENGTH + 1))):
        refresh = cache.explicit_refresher(_admin_request(), _Replies(cache), _resolve)
        with pytest.raises(ValueError):
            asyncio.run(refresh(location))


def test_explicit_authorization_failure_does_not_save_or_retry_the_lookup() -> None:
    async def scenario() -> None:
        cache = FileReferenceCache()
        requests = []

        async def invoke(request: object) -> object:
            requests.append(weakref.ref(request))
            raise Unauthorized()

        refresh = cache.explicit_refresher(_transaction_request(), invoke, _resolve)
        with pytest.raises(Unauthorized):
            await refresh(_location())
        gc.collect()
        assert len(requests) == 1 and requests[0]() is None
        assert await refresh(_location()) == _location()
        assert await _refresh(cache, _Replies(cache)) == _location()

    asyncio.run(scenario())


@pytest.mark.parametrize(
    "wallet", [types.InputPeerChannel(channel_id=12, access_hash=23), types.InputPeerUser(user_id=12, access_hash=99)]
)
def test_explicit_transaction_target_is_the_wallet_owner_not_the_media_seller(wallet: object) -> None:
    cache = FileReferenceCache()
    source = functions.PaymentsGetStarsTransactionsByID(peer=wallet, id=(types.InputStarsTransaction(id="tx"),))
    replies = _Replies(cache, _transaction_result())
    refresh = cache.explicit_refresher(source, replies, _resolve)
    assert asyncio.run(refresh(_location())) == _location(b"new")
    assert replies.requests == [source]


def test_explicit_paid_bot_message_renews_a_photo_thumbnail_in_a_revealed_album() -> None:
    cache = FileReferenceCache()

    def album(reference: bytes) -> tuple[types.MessageExtendedMedia, ...]:
        return (
            types.MessageExtendedMedia(media=types.MessageMediaDocument(document=_document(reference))),
            types.MessageExtendedMedia(media=types.MessageMediaPhoto(photo=_photo(reference))),
        )

    source = _message(media=types.MessageMediaPaidMedia(stars_amount=1, extended_media=album(b"old")))
    update = types.UpdateMessageExtendedMedia(peer=source.peer_id, msg_id=source.id, extended_media=album(b"new"))
    replies = _Replies(cache, types.UpdateShort(update=update, date=1))
    refresh = cache.explicit_refresher(source, replies, _resolve)
    location = types.InputPhotoFileLocation(id=17, access_hash=-22, file_reference=b"old", thumb_size="x")
    assert asyncio.run(refresh(location)) == types.InputPhotoFileLocation(
        id=17, access_hash=-22, file_reference=b"new", thumb_size="x"
    )
    assert replies.requests == [
        functions.MessagesGetExtendedMedia(peer=types.InputPeerUser(user_id=8, access_hash=-777), id=(5,))
    ]


def test_poll_update_cannot_bypass_a_parent_messages_forwarding_restriction_or_seed_a_sticker_fallback() -> None:
    peer = types.PeerUser(user_id=8)
    sticker = types.DocumentAttributeSticker(alt="!", stickerset=types.InputStickerSetID(id=9, access_hash=-4))
    attachment = types.MessageMediaDocument(document=_document(b"unverified", attributes=(sticker,)))
    update = types.UpdateMessagePoll(
        peer=peer, msg_id=5, poll_id=9, results=types.PollResults(solution_media=attachment)
    )
    for reply in (_messages(_message(b"secret", protected=True)), NotFound()):
        cache = FileReferenceCache()
        cache.observe_update(update)
        replies = _Replies(cache, reply)
        if isinstance(reply, NotFound):
            assert asyncio.run(_refresh(cache, replies)) == _location()
        else:
            with pytest.raises(MediaDownloadError, match="protected"):
                asyncio.run(_refresh(cache, replies))
        assert replies.requests == [functions.MessagesGetMessages(id=(types.InputMessageID(id=5),))]


def _short_send_request(
    *, peer: object | None = None, media: object | None = None, **kwargs: Any
) -> functions.MessagesSendMedia:
    return functions.MessagesSendMedia(
        peer=peer or types.InputPeerUser(user_id=8, access_hash=-777),
        media=media or input_media_from_file_id(encode_file_id(_document())),
        message="",
        random_id=992,
        **kwargs,
    )


def _short_sent(media: object | None = None, **kwargs: Any) -> types.UpdateShortSentMessage:
    return types.UpdateShortSentMessage(
        id=5,
        pts=15,
        pts_count=1,
        date=10,
        out=True,
        media=media or types.MessageMediaDocument(document=_document()),
        **kwargs,
    )


@pytest.mark.parametrize(
    "destination, raw_peer",
    [
        (types.InputPeerSelf(), types.PeerUser(user_id=8)),
        (types.InputPeerUser(user_id=8, access_hash=-777), types.PeerUser(user_id=8)),
        (types.InputPeerUserFromMessage(peer=types.InputPeerSelf(), msg_id=7, user_id=8), types.PeerUser(user_id=8)),
        (types.InputPeerChat(chat_id=8), types.PeerChat(chat_id=8)),
        (types.InputPeerChannel(channel_id=8, access_hash=-777), types.PeerChannel(channel_id=8)),
        (
            types.InputPeerChannelFromMessage(peer=types.InputPeerSelf(), msg_id=7, channel_id=8),
            types.PeerChannel(channel_id=8),
        ),
    ],
)
def test_short_sent_origin_uses_the_committed_destination_and_server_message_id(
    destination: object, raw_peer: object
) -> None:
    cache = FileReferenceCache()
    request = _short_send_request(peer=destination)
    result = _short_sent()
    cache.observe(request, result)
    cache.observe_update(result)
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()
    cache.observe_short_sent(
        type(request).deserialize(request.serialize()), type(result).deserialize(result.serialize()), 8
    )
    expected: object = functions.MessagesGetMessages(id=(types.InputMessageID(id=5),))
    if isinstance(raw_peer, types.PeerChannel):
        expected = functions.ChannelsGetMessages(
            channel=types.InputChannel(channel_id=8, access_hash=-777), id=(types.InputMessageID(id=5),)
        )
    _check_lookup(cache, expected, _messages(_message(b"new", peer=raw_peer)))


def test_short_sent_text_with_a_generated_preview_does_not_replay_the_text_or_url() -> None:
    cache = FileReferenceCache()
    request = functions.MessagesSendMessage(
        peer=types.InputPeerUser(user_id=8, access_hash=-777), message="preview", random_id=1
    )
    result = _short_sent(types.MessageMediaWebPage(webpage=_preview()))
    cache.observe_short_sent(request, result)
    fresh = types.MessageMediaWebPage(webpage=_preview(_document(b"new")))
    _check_lookup(
        cache, functions.MessagesGetMessages(id=(types.InputMessageID(id=5),)), _messages(_message(media=fresh))
    )


@pytest.mark.parametrize(
    "send",
    [
        _short_send_request(peer=types.InputPeerSelf()),
        _short_send_request(peer=types.InputPeerEmpty()),
        _short_send_request(quick_reply_shortcut=types.InputQuickReplyShortcutId(shortcut_id=4)),
        _short_send_request(schedule_date=90),
        _short_send_request(schedule_repeat_period=3600),
        _short_send_request(allow_paid_stars=5),
        _short_send_request(allow_paid_floodskip=True),
        _short_send_request(noforwards=True),
        _short_send_request(media=types.InputMediaPaidMedia(stars_amount=5, extended_media=())),
        _short_send_request(
            media=types.InputMediaDocument(
                id=types.InputDocument(id=17, access_hash=-22, file_reference=b"original"), ttl_seconds=4
            )
        ),
        functions.InvokeWithoutUpdates(query=_short_send_request()),
        functions.UpdatesGetState(),
    ],
)
def test_short_sent_outside_an_ordinary_send_has_no_automatic_origin(send: object) -> None:
    cache = FileReferenceCache()
    cache.observe_short_sent(send, _short_sent())
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


@pytest.mark.parametrize("explicit", [True, False])
def test_read_only_getter_failure_cannot_recursively_renew_its_own_input(explicit: bool) -> None:
    async def scenario() -> None:
        cache = FileReferenceCache()
        cache.observe_update(_message())
        target = types.InputDocument(id=17, access_hash=-22, file_reference=b"old")
        calls = 0

        async def invoke(request: object) -> object:
            nonlocal calls
            calls += 1
            assert calls == 1
            assert await cache.renew_location(target, invoke, _resolve) is target
            if explicit:
                assert isinstance(request, functions.MessagesGetWebPage)
                return _preview_result(_document(b"new"))
            assert isinstance(request, functions.MessagesGetMessages)
            return _messages(_message(b"new"))

        if explicit:
            callback = cache.explicit_refresher(_preview(), invoke, _resolve)
            assert await asyncio.wait_for(callback(_location()), 2) == _location(b"new")
        else:
            assert await asyncio.wait_for(cache.renew_location(target, invoke, _resolve), 2) == types.InputDocument(
                id=17, access_hash=-22, file_reference=b"new"
            )
        assert calls == 1
        replies = _Replies(cache, _messages(_message(b"second")))
        assert await cache.renew_location(_location(b"old" if explicit else b"new"), replies, _resolve) == _location(
            b"second"
        )
        assert len(replies.requests) == 1

    asyncio.run(scenario())


def _short_reply(*, group: bool = False, ephemeral: bool = False, ttl_period: int | None = None) -> object:
    header = types.MessageReplyHeader(
        reply_to_msg_id=1,
        reply_to_ephemeral=ephemeral,
        reply_media=types.MessageMediaDocument(document=_document(b"unchecked")),
    )
    if group:
        return types.UpdateShortChatMessage(
            id=5, from_id=9, chat_id=8, message="", pts=1, pts_count=1, date=1, reply_to=header, ttl_period=ttl_period
        )
    return types.UpdateShortMessage(
        id=5, user_id=8, message="", pts=1, pts_count=1, date=1, reply_to=header, ttl_period=ttl_period
    )


@pytest.mark.parametrize("group", [False, True])
def test_short_reply_is_only_a_hint_until_the_containing_message_is_refetched(group: bool) -> None:
    cache = FileReferenceCache()
    update = _short_reply(group=group)
    cache.observe(None, update)
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()
    cache.observe_update(update)
    peer = types.PeerChat(chat_id=8) if group else types.PeerUser(user_id=8)
    header = types.MessageReplyHeader(
        reply_to_msg_id=1, reply_media=types.MessageMediaDocument(document=_document(b"new"))
    )
    reply = types.Message(id=5, date=1, peer_id=peer, message="", reply_to=header)
    _check_lookup(cache, functions.MessagesGetMessages(id=(types.InputMessageID(id=5),)), _messages(reply))


@pytest.mark.parametrize(
    "kind", ["ordinary", "service", "sent", "private-reply", "group-reply", "ephemeral-reply", "paid"]
)
def test_auto_delete_and_ephemeral_messages_cannot_supply_cached_or_attached_references(kind: str) -> None:
    cache = FileReferenceCache()
    source: Any
    if kind == "sent":
        source = _short_sent(ttl_period=60)
        cache.observe_short_sent(_short_send_request(), source)
    elif kind == "service":
        source = types.MessageService(
            id=5,
            date=1,
            peer_id=types.PeerUser(user_id=8),
            ttl_period=60,
            action=types.MessageActionChatEditPhoto(photo=_photo(b"timed")),
        )
        cache.observe_update(source)
    elif kind == "ordinary":
        source = _message(b"timed", ttl_period=60)
        cache.observe(None, _messages(source))
        cache.observe_update(source)
        cache.observe_update(_message(b"unrelated", number=7))
        assert cache.refresher(source, _Replies(cache), _resolve) is None
        cache.clear()
    elif kind == "paid":
        source = _message(media=_paid_message().media, ttl_period=60)
        with pytest.raises(MediaDownloadError, match="protected"):
            cache.explicit_refresher(source, _Replies(cache), _resolve)
    else:
        source = _short_reply(
            group=kind == "group-reply",
            ephemeral=kind == "ephemeral-reply",
            ttl_period=None if kind == "ephemeral-reply" else 60,
        )
        cache.observe_update(source)
    assert cache.refresher(source, _Replies(cache), _resolve) is None
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()
    photo = types.InputPhotoFileLocation(id=17, access_hash=-22, file_reference=b"old", thumb_size="m")
    assert asyncio.run(_refresh(cache, _Replies(cache), location=photo)) == photo


@pytest.mark.parametrize("guard", ["ttl", "noforwards"])
def test_edit_with_removed_media_revokes_its_previously_reusable_reference(guard: str) -> None:
    cache = FileReferenceCache()
    cache.observe_update(_message(b"old-copy"))
    edited = types.Message(
        id=5,
        peer_id=types.PeerUser(user_id=8),
        date=2,
        message="deleted",
        ttl_period=60 if guard == "ttl" else None,
        noforwards=guard == "noforwards",
    )
    cache.observe_update(types.UpdateEditMessage(message=edited, pts=2, pts_count=1))
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


def _pending_preview(page: int = 80, *, channel: int = 0, number: int = 5, **kwargs: Any) -> types.Message:
    peer = types.PeerChannel(channel_id=channel) if channel else types.PeerUser(user_id=8)
    pending = types.WebPagePending(id=page, date=1, url="https://example.test/temporary")
    return _message(number=number, peer=peer, media=types.MessageMediaWebPage(webpage=pending), **kwargs)


def _completed_preview(page: int = 80, *, channel: int = 0, empty: bool = False) -> object:
    preview = types.WebPageEmpty(id=page) if empty else _preview(_document(b"unchecked"), page_id=page)
    if channel:
        return types.UpdateChannelWebPage(channel_id=channel, webpage=preview, pts=2, pts_count=1)
    return types.UpdateWebPage(webpage=preview, pts=2, pts_count=1)


@pytest.mark.parametrize("route", ["history", "committed", "channel", "short"])
def test_completed_preview_requires_a_matching_scope_and_refetches_only_the_original_message(route: str) -> None:
    cache = FileReferenceCache()
    channel = 8 if route == "channel" else 0
    message = _pending_preview(channel=channel)
    parent = message.peer_id
    source = weakref.ref(message)
    assert isinstance(message.media, types.MessageMediaWebPage)
    preview = weakref.ref(message.media.webpage)
    if route == "history":
        cache.observe(functions.MessagesGetMessages(id=(types.InputMessageID(id=5),)), _messages(message))
    elif route == "short":
        cache.observe_short_sent(
            functions.MessagesSendMessage(
                peer=types.InputPeerUser(user_id=8, access_hash=-777), message="preview", random_id=1
            ),
            _short_sent(message.media),
        )
    else:
        cache.observe_update(message)
    del message
    gc.collect()
    assert source() is preview() is None
    cache.observe_update(_completed_preview(81, channel=channel))
    cache.observe_update(_completed_preview(channel=0 if channel else 8))
    cache.observe_update(_completed_preview(channel=9))
    cache.observe(None, types.UpdateShort(update=_completed_preview(channel=channel), date=1))
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()
    cache.observe_update(_completed_preview(channel=channel))
    expected: object = functions.MessagesGetMessages(id=(types.InputMessageID(id=5),))
    if channel:
        expected = functions.ChannelsGetMessages(
            channel=types.InputChannel(channel_id=8, access_hash=-777), id=(types.InputMessageID(id=5),)
        )
    refreshed = _message(peer=parent, media=types.MessageMediaWebPage(webpage=_preview(_document(b"new"), page_id=80)))
    _check_lookup(cache, expected, _messages(refreshed))


@pytest.mark.parametrize(
    "route", ["unknown", "protected", "ttl", "clear", "bounded", "revoked", "replaced", "empty", "shortcut", "attached"]
)
def test_unusable_pending_previews_never_enable_a_url_or_message_lookup(route: str) -> None:
    cache = FileReferenceCache(capacity=1)
    pending = _pending_preview(
        channel=8,
        protected=route == "protected",
        ttl_period=60 if route == "ttl" else None,
        shortcut=5 if route == "shortcut" else None,
    )
    if route == "attached":
        assert asyncio.run(_refresh(cache, _Replies(cache), source=pending)) == _location()
    elif route != "unknown":
        cache.observe_update(pending)
    if route == "clear":
        cache.clear()
    elif route == "bounded":
        cache.observe_update(_pending_preview(81, channel=8, number=6))
    elif route == "revoked":
        cache.observe_chats((_protected_channel(),))
        cache.observe_chats((types.Channel(id=8, title="ok", photo=types.ChatPhotoEmpty(), date=1),))
    elif route == "replaced":
        new = types.Message(id=5, date=2, peer_id=pending.peer_id, message="edited")
        cache.observe_update(types.UpdateEditChannelMessage(message=new, pts=2, pts_count=1))
    elif route == "empty":
        cache.observe_update(_completed_preview(channel=8, empty=True))
    cache.observe_update(_completed_preview(channel=8))
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


def test_completed_preview_does_not_override_protection_during_the_parent_lookup() -> None:
    cache = FileReferenceCache()
    cache.observe_update(_pending_preview())
    cache.observe_update(_completed_preview())
    replies = _Replies(cache, _messages(_message(b"secret", protected=True)))
    with pytest.raises(MediaDownloadError, match="protected"):
        asyncio.run(_refresh(cache, replies))
    assert len(replies.requests) == 1
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


def _nested_poll(media: object, *, solution: object | None = None) -> types.MessageMediaPoll:
    text = types.TextWithEntities(text="question", entities=())
    poll = types.Poll(id=5, question=text, answers=(types.PollAnswer(text=text, option=b"1", media=media),), hash=5)
    return types.MessageMediaPoll(poll=poll, results=types.PollResults(solution_media=solution))


@pytest.mark.parametrize("route", ["nested", "reply", "story", "preview", "welcome", "welcome-reply"])
def test_nested_poll_assets_retain_the_correct_enclosing_origin(route: str) -> None:
    cache = FileReferenceCache()
    peer = types.PeerChannel(channel_id=10)
    owner = types.InputPeerChannel(channel_id=10, access_hash=-777)
    getter: object
    if route == "story":
        getter = functions.StoriesGetStoriesByID(peer=owner, id=(3,))
    elif route == "preview":
        getter = functions.BotsGetPreviewMedias(bot=types.InputUser(user_id=8, access_hash=-777))
    elif route.startswith("welcome"):
        getter = functions.EphemeralGetWelcomeMessages(peer=owner, hash=0)
    else:
        getter = functions.MessagesGetMessages(id=(types.InputMessageID(id=5),))

    def result(reference: bytes) -> object:
        nested = _nested_poll(_nested_poll(types.MessageMediaDocument(document=_document(reference))))
        reply = types.MessageReplyHeader(reply_to_msg_id=2, reply_media=nested)
        if route == "story":
            return types.StoriesStories(
                count=1, stories=(types.StoryItem(id=3, date=1, expire_date=2, media=nested),), chats=(), users=()
            )
        if route == "preview":
            return (types.BotPreviewMedia(date=1, media=nested),)
        if route.startswith("welcome"):
            template = types.EphemeralMessage(
                id=5,
                date=1,
                from_id=types.PeerUser(user_id=8),
                peer_id=peer,
                receiver_id=9,
                message="",
                welcome_template=True,
                media=nested if route == "welcome" else None,
                reply_to=reply if route == "welcome-reply" else None,
            )
            return types.EphemeralWelcomeMessages(hash=1, messages=(template,))
        if route == "reply":
            return _messages(types.Message(id=5, peer_id=types.PeerUser(user_id=8), message="", date=1, reply_to=reply))
        return _messages(_message(media=nested))

    cache.observe(getter, result(b"old"))
    _check_lookup(cache, getter, result(b"new"))


def test_a_deep_poll_branch_cannot_exhaust_recursion_or_hide_an_eligible_sibling() -> None:
    cache = FileReferenceCache()
    nested: object = types.MessageMediaDocument(document=_document(b"deep", identifier=18))
    for _ in range(1500):
        nested = _nested_poll(nested)
    cache.observe_update(
        _message(media=_nested_poll(nested, solution=types.MessageMediaDocument(document=_document(b"good"))))
    )
    assert asyncio.run(_refresh(cache, _Replies(cache), location=_location(identifier=18))) == _location(identifier=18)
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location(b"good")


def test_a_timed_nested_poll_attachment_cannot_seed_a_reference_or_sticker_fallback() -> None:
    cache = FileReferenceCache()
    document = _document(
        b"timed",
        attributes=(types.DocumentAttributeSticker(alt="!", stickerset=types.InputStickerSetID(id=7, access_hash=3)),),
    )
    cache.observe_update(
        _message(media=_nested_poll(_nested_poll(types.MessageMediaDocument(document=document, ttl_seconds=1))))
    )
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


@pytest.mark.parametrize(
    "target",
    [
        *(
            types.NAME_MAP[name]()
            for name in types.NAME_MAP
            if name.startswith("inputStickerSet")
            and name != "inputStickerSetEmpty"
            and types.NAME_MAP[name].RESULT_TYPE == "InputStickerSet"
            and not types.NAME_MAP[name].TL_FIELDS
        ),
        types.InputStickerSetDice(emoticon="🎯"),
    ],
)
def test_builtin_sticker_locators_from_the_pinned_schema_preserve_the_selected_set(target: object) -> None:
    cache = FileReferenceCache()
    sticker = _document(attributes=(types.DocumentAttributeSticker(alt="!", stickerset=target),))
    group = types.StickerSet(id=99, access_hash=-44, title="Set", short_name="test", count=1, hash=4)
    getter = functions.MessagesGetStickerSet(stickerset=target, hash=0)
    cache.observe_update(_message(media=types.MessageMediaDocument(document=sticker)))
    replies = _Replies(
        cache, NotFound(), types.MessagesStickerSet(set=group, packs=(), keywords=(), documents=(_document(b"new"),))
    )
    assert asyncio.run(_refresh(cache, replies)) == _location(b"new")
    assert replies.requests == [functions.MessagesGetMessages(id=(types.InputMessageID(id=5),)), getter]


@pytest.mark.parametrize(
    "target",
    [
        types.InputStickerSetEmpty(),
        types.InputStickerSetDice(emoticon=""),
        types.InputStickerSetDice(emoticon="x" * 65),
        types.InputStickerSetShortName(short_name="x" * 129),
    ],
)
def test_empty_and_oversized_sticker_locators_are_not_retained(target: object) -> None:
    cache = FileReferenceCache()
    sticker = _document(attributes=(types.DocumentAttributeSticker(alt="!", stickerset=target),))
    replies = _Replies(cache)
    assert asyncio.run(_refresh(cache, replies, source=sticker)) == _location()
    assert not replies.requests


def _skipped_method_responses() -> tuple[tuple[TLRequest, Any], ...]:
    peer = types.InputPeerSelf()
    bot = types.InputUserSelf()
    group = types.StickerSet(id=99, access_hash=-44, title="Set", short_name="test", count=1, hash=4)
    sticker = _document(
        b"skipped",
        attributes=(
            types.DocumentAttributeSticker(
                alt="!", stickerset=types.InputStickerSetID(id=group.id, access_hash=group.access_hash)
            ),
        ),
    )
    attachment = types.MessageMediaDocument(document=sticker)
    uploaded = input_media_from_file_id(encode_file_id(_document()))
    invite = types.ChatInvite(title="test", photo=_photo(b"skipped"), participants_count=1, color=0)
    sponsored = types.SponsoredMessage(
        random_id=b"ad", url="https://example.test", title="title", message="", button_text="", media=attachment
    )
    ads = types.MessagesSponsoredMessages(messages=(sponsored,), users=(), chats=())
    inline = types.BotInlineMediaResult(
        id="i", type="video", document=sticker, send_message=types.BotInlineMessageMediaAuto(message="")
    )
    recent = (
        types.RecentMeUrlChatInvite(url="invite", chat_invite=invite),
        types.RecentMeUrlStickerSet(url="set", set=types.StickerSetCovered(set=group, cover=sticker)),
    )
    return (
        (functions.MessagesGetSponsoredMessages(peer=peer), ads),
        (functions.FeedGetSponsoredMessages(), ads),
        (
            functions.HelpGetAppUpdate(source="test"),
            types.HelpAppUpdate(id=1, version="1", text="", entities=(), document=sticker),
        ),
        (functions.HelpGetRecentMeUrls(referer="test"), types.HelpRecentMeUrls(urls=recent, chats=(), users=())),
        (functions.MessagesCheckChatInvite(hash="invite"), invite),
        (
            functions.MessagesGetInlineBotResults(bot=bot, peer=peer, query="", offset=""),
            types.MessagesBotResults(query_id=1, results=(inline,), cache_time=1, users=()),
        ),
        (
            functions.MessagesGetPreparedInlineMessage(bot=bot, id="i"),
            types.MessagesPreparedInlineMessage(query_id=1, result=inline, peer_types=(), cache_time=1, users=()),
        ),
        (functions.MessagesUploadMedia(peer=peer, media=uploaded), attachment),
        (functions.MessagesUploadImportedMedia(peer=peer, import_id=1, file_name="v", media=uploaded), attachment),
        (
            functions.MessagesGetTranscriptionModels(version=0),
            (types.TranscriptionModel(document=sticker, languages=("en",), version=1),),
        ),
        (functions.MessagesGetVoipModels(version=0), (types.VoipModel(document=sticker, version=1),)),
        (
            functions.MessagesGetWebPagePreview(message="preview"),
            types.MessagesWebPagePreview(
                media=types.MessageMediaWebPage(webpage=_preview(sticker)), chats=(), users=()
            ),
        ),
        (functions.MessagesGetCustomEmojiDocuments(document_id=(17,)), (sticker,)),
        (
            functions.AccountUploadTheme(
                file=types.InputFile(id=1, parts=1, name="theme", md5_checksum=""),
                file_name="theme",
                mime_type="application/octet-stream",
            ),
            sticker,
        ),
    )


@pytest.mark.parametrize(
    "method, response", _skipped_method_responses(), ids=lambda value: getattr(value, "QUALNAME", None)
)
def test_excluded_method_responses_do_not_store_sticker_fallbacks_or_references(
    method: TLRequest, response: Any
) -> None:
    cache = FileReferenceCache()
    read = type(method).deserialize(method.serialize())
    decoded = (
        tuple(type(item).deserialize(item.serialize()) for item in response)
        if isinstance(response, tuple)
        else type(response).deserialize(response.serialize())
    )
    cache.observe(read, decoded)
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()
    photo = types.InputPhotoFileLocation(id=17, access_hash=-22, file_reference=b"old", thumb_size="m")
    assert asyncio.run(_refresh(cache, _Replies(cache), location=photo)) == photo
    cache.observe_update(_message(b"confirmed"))
    cache.observe(read, decoded)
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location(b"confirmed")


def _isolated_update_contexts() -> tuple[Any, ...]:
    peer = types.PeerUser(user_id=8)
    rich = types.RichMessage(blocks=(), photos=(), documents=(_document(b"ignored"),))
    draft = types.SendMessageRichMessageDraftAction(random_id=1, rich_message=rich)
    template = _template(b"ignored")
    message = _message(b"ignored")
    return (
        types.UpdateServiceNotification(type="info", message="", media=message.media, entities=()),
        types.UpdateNewEphemeralMessage(message=template),
        types.UpdateEditEphemeralMessage(message=template),
        types.UpdateEphemeralBotCallbackQuery(query_id=2, user_id=8, msg_id=5, data=b"test", message=template),
        types.UpdateUserTyping(user_id=8, action=draft),
        types.UpdateChatUserTyping(chat_id=9, from_id=peer, action=draft),
        types.UpdateChannelUserTyping(channel_id=10, from_id=peer, action=draft),
        types.UpdateDraftMessage(peer=peer, draft=types.DraftMessage(date=1, message="", rich_message=rich)),
        types.UpdateBotNewBusinessMessage(connection_id="test", message=message, reply_to_message=message, qts=1),
        types.UpdateBotEditBusinessMessage(connection_id="test", message=message, reply_to_message=message, qts=1),
        types.UpdateBusinessBotCallbackQuery(
            query_id=1, user_id=8, connection_id="test", message=message, reply_to_message=message, chat_instance=2
        ),
        types.UpdateBotGuestChatQuery(query_id=2, message=message, reference_messages=(message,), qts=1),
    )


@pytest.mark.parametrize("event", _isolated_update_contexts(), ids=lambda event: event.QUALNAME)
def test_ephemeral_draft_guest_and_business_updates_cannot_supply_an_ordinary_message_origin(event: Any) -> None:
    cache = FileReferenceCache()
    cache.observe_update(type(event).deserialize(event.serialize()))
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


def test_gift_containers_and_generated_text_results_do_not_contribute_sticker_origins() -> None:
    cache = FileReferenceCache()
    sticker = _document(
        b"skipped",
        attributes=(types.DocumentAttributeSticker(alt="!", stickerset=types.InputStickerSetID(id=3, access_hash=4)),),
    )
    rich = types.RichMessage(blocks=(), photos=(), documents=(sticker,))
    attribute = types.StarGiftAttributeModel(
        name="model", document=sticker, rarity=types.StarGiftAttributeRarity(permille=1)
    )
    ordinary = types.StarGift(id=3, sticker=sticker, stars=2, convert_stars=1)
    unique = types.StarGiftUnique(
        id=4,
        gift_id=3,
        title="gift",
        slug="gift-1",
        num=1,
        attributes=(attribute,),
        availability_issued=1,
        availability_total=2,
    )
    collection = types.StarGiftCollection(collection_id=1, title="collection", gifts_count=1, hash=1, icon=sticker)
    results: tuple[Any, ...] = (
        types.MessagesTranslatedRichMessage(result=(rich,)),
        types.MessagesComposedRichMessageWithAI(result=rich),
        types.PaymentsStarGifts(hash=1, gifts=(ordinary, unique), chats=(), users=()),
        types.PaymentsStarGiftUpgradeAttributes(attributes=(attribute,)),
        types.PaymentsStarGiftUpgradePreview(sample_attributes=(attribute,), prices=(), next_prices=()),
        types.PaymentsStarGiftCollections(collections=(collection,)),
        types.PaymentsResaleStarGifts(
            count=1, gifts=(unique,), attributes=(attribute,), attributes_hash=3, chats=(), users=()
        ),
    )
    for result in results:
        cache.observe(None, type(result).deserialize(result.serialize()))
    for action in (types.MessageActionStarGift(gift=ordinary), types.MessageActionStarGiftUnique(gift=unique)):
        message = types.MessageService(id=5, date=1, peer_id=types.PeerUser(user_id=8), action=action)
        cache.observe_update(type(message).deserialize(message.serialize()))
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


def test_public_collection_preview_uses_only_the_containing_message_for_its_document_icons() -> None:
    cache = FileReferenceCache()

    def message(reference: bytes) -> types.Message:
        preview = types.WebPage(
            id=99,
            url="https://example.test/collection",
            display_url="",
            hash=1,
            attributes=(types.WebPageAttributeStarGiftCollection(icons=(_document(reference),)),),
        )
        return _message(media=types.MessageMediaWebPage(webpage=preview))

    cache.observe_update(message(b"old"))
    _check_lookup(cache, functions.MessagesGetMessages(id=(types.InputMessageID(id=5),)), _messages(message(b"new")))


def test_wrong_method_result_and_scheduled_or_shortcut_namespaces_cannot_seed_ordinary_sources() -> None:
    cache = FileReferenceCache()
    cache.observe(functions.UpdatesGetState(), _messages(_message(b"unrelated")))
    cache.observe(
        functions.MessagesGetScheduledHistory(peer=types.InputPeerUser(user_id=99, access_hash=3), hash=0),
        _messages(_message(b"wrong-owner")),
    )
    cache.observe(
        functions.MessagesGetQuickReplyMessages(shortcut_id=7, hash=0),
        _messages(_message(b"missing"), _message(b"other", shortcut=8)),
    )
    cache.observe_update(types.UpdateQuickReplyMessage(message=_message(b"missing")))
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


def test_protected_story_removed_during_refresh_stops_a_parent_message_fallback() -> None:
    cache = FileReferenceCache()
    owner = types.PeerChannel(channel_id=8)
    story = types.StoryItem(id=99, date=1, expire_date=2, media=types.MessageMediaDocument(document=_document()))
    cache.observe_update(_message(media=types.MessageMediaStory(peer=owner, id=99, story=story)))
    removed = types.StoryItem(id=99, date=1, expire_date=2, media=types.MessageMediaEmpty(), noforwards=True)
    replies = _Replies(cache, types.StoriesStories(count=1, stories=(removed,), chats=(), users=()))
    with pytest.raises(MediaDownloadError, match="protected"):
        asyncio.run(_refresh(cache, replies))
    assert len(replies.requests) == 1
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


def test_profile_wallpaper_has_a_full_profile_fallback_revoked_by_private_chat_protection() -> None:
    cache = FileReferenceCache()
    user = types.InputUser(user_id=8, access_hash=-777)
    getter = functions.UsersGetFullUser(id=user)

    def full(reference: bytes) -> types.UsersUserFull:
        info = types.UserFull(
            id=8,
            settings=types.PeerSettings(),
            notify_settings=types.PeerNotifySettings(),
            common_chats_count=0,
            wallpaper=_wallpaper(reference),
        )
        return types.UsersUserFull(full_user=info, users=(), chats=())

    cache.observe(getter, full(b"old"))
    replies = _Replies(cache, NotFound(), full(b"new"))
    assert asyncio.run(_refresh(cache, replies)) == _location(b"new")
    assert replies.requests == [
        functions.AccountGetWallPaper(wallpaper=types.InputWallPaper(id=77, access_hash=-91)),
        getter,
    ]
    cache.observe(getter, _profile(protected=True))
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


def test_unrelated_timed_poll_media_cannot_block_a_different_eligible_solution_file() -> None:
    cache = FileReferenceCache()

    def poll(reference: bytes) -> types.Message:
        timed = types.MessageMediaDocument(document=_document(b"protected", identifier=18), ttl_seconds=1)
        ordinary = types.MessageMediaDocument(document=_document(reference))
        return _message(media=_nested_poll(timed, solution=ordinary))

    cache.observe_update(poll(b"old"))
    _check_lookup(cache, functions.MessagesGetMessages(id=(types.InputMessageID(id=5),)), _messages(poll(b"new")))
    assert asyncio.run(_refresh(cache, _Replies(cache), location=_location(identifier=18))) == _location(identifier=18)


@pytest.mark.parametrize("route", ["message", "poll", "webpage"])
def test_story_in_a_quoted_or_poll_attachment_can_fall_back_to_its_matching_parent(route: str) -> None:
    cache = FileReferenceCache()
    owner = types.PeerChannel(channel_id=88)

    def message(reference: bytes) -> types.Message:
        story = types.StoryItem(
            id=99, date=1, expire_date=2, media=types.MessageMediaDocument(document=_document(reference))
        )
        item = types.MessageMediaStory(peer=owner, id=99, story=story)
        if route == "poll":
            return _message(media=_nested_poll(item))
        if route == "webpage":
            preview = types.WebPage(
                id=1,
                url="https://example.test/preview",
                display_url="",
                hash=1,
                attributes=(types.WebPageAttributeStory(peer=owner, id=99, story=story),),
            )
            return _message(media=types.MessageMediaWebPage(webpage=preview))
        return types.Message(
            id=5,
            date=1,
            peer_id=types.PeerUser(user_id=8),
            message="",
            reply_to=types.MessageReplyHeader(reply_media=item),
        )

    cache.observe_update(message(b"old"))
    replies = _Replies(cache, NotFound(), _messages(message(b"new")))
    assert asyncio.run(_refresh(cache, replies)) == _location(b"new")
    assert replies.requests == [
        functions.StoriesGetStoriesByID(peer=types.InputPeerChannel(channel_id=88, access_hash=-777), id=(99,)),
        functions.MessagesGetMessages(id=(types.InputMessageID(id=5),)),
    ]


@pytest.mark.parametrize("restricted", ["ephemeral", "different-owner", "protected"])
def test_welcome_template_replies_cannot_import_cross_peer_or_ephemeral_attachments(restricted: str) -> None:
    cache = FileReferenceCache()
    owner = types.InputPeerChannel(channel_id=10, access_hash=-777)
    reply = types.MessageReplyHeader(
        reply_to_msg_id=7,
        reply_media=types.MessageMediaDocument(document=_document(b"unchecked")),
        reply_to_ephemeral=restricted == "ephemeral",
        reply_to_peer_id=types.PeerChannel(channel_id=3) if restricted == "different-owner" else None,
    )
    template = types.EphemeralMessage(
        id=5,
        peer_id=types.PeerChannel(channel_id=10),
        from_id=types.PeerUser(user_id=8),
        receiver_id=9,
        date=1,
        message="",
        welcome_template=True,
        noforwards=restricted == "protected",
        reply_to=reply,
    )
    cache.observe(
        functions.EphemeralGetWelcomeMessages(peer=owner, hash=0),
        types.EphemeralWelcomeMessages(hash=1, messages=(template,)),
    )
    assert asyncio.run(_refresh(cache, _Replies(cache))) == _location()


def test_quick_reply_list_accepts_only_messages_belonging_to_returned_shortcuts() -> None:
    cache = FileReferenceCache()
    group = types.QuickReply(shortcut_id=7, shortcut="test", top_message=5, count=1)
    result = types.MessagesQuickReplies(
        quick_replies=(group,),
        messages=(_message(shortcut=7), _message(b"other", shortcut=8), _message(b"unscoped")),
        chats=(),
        users=(),
    )
    cache.observe(functions.MessagesGetQuickReplies(hash=0), type(result).deserialize(result.serialize()))
    _check_lookup(
        cache,
        functions.MessagesGetQuickReplyMessages(shortcut_id=7, id=(5,), hash=0),
        _messages(_message(b"new", shortcut=7)),
    )


def test_matching_channel_snapshot_retains_service_photos_without_applying_historical_toggles() -> None:
    cache = FileReferenceCache()
    peer = types.PeerChannel(channel_id=8)

    def photo(reference: bytes) -> types.MessageService:
        return types.MessageService(
            id=5, date=1, peer_id=peer, action=types.MessageActionChatEditPhoto(photo=_photo(reference))
        )

    toggle = types.MessageService(
        id=3, date=1, peer_id=peer, action=types.MessageActionNoForwardsToggle(prev_value=False, new_value=True)
    )
    cache.observe_update(types.UpdateChannelTooLong(channel_id=8, last_message=toggle))
    cache.observe_update(types.UpdateChannelTooLong(channel_id=8, last_message=photo(b"old")))
    cache.observe_update(types.UpdateChannelTooLong(channel_id=9, last_message=photo(b"wrong-owner")))
    _check_lookup(
        cache,
        functions.ChannelsGetMessages(
            channel=types.InputChannel(channel_id=8, access_hash=-777), id=(types.InputMessageID(id=5),)
        ),
        _messages(photo(b"new")),
        photo=True,
    )
