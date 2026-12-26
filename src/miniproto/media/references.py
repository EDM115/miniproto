"""Login-local sources for renewing Telegram document and photo references.

Only known media-bearing paths are inspected. The cache keeps bounded source descriptors and reference bytes, never complete messages, user records or session credentials.
"""

from __future__ import annotations

import asyncio
from collections import OrderedDict
from collections.abc import Awaitable, Callable, Coroutine, Iterable, Iterator
from contextvars import ContextVar
from dataclasses import dataclass, replace
from typing import Any, Literal, cast
from weakref import ReferenceType, ref

from miniproto.errors import BadRequest, Forbidden, NotFound
from miniproto.file_id import MAX_FILE_REFERENCE_LENGTH, _is_protected_media
from miniproto.media._reference_sources import (
    _ASSET_RESULTS,
    _VECTOR_METHODS,
    _assets,
    _AssetSource,
    _bot_app,
    _embedded_files,
    _media_files,
    _media_parts,
    _peer,
    _PeerSource,
    _sticker_source,
    _theme,
    _wallpaper,
    _webpage_files,
)
from miniproto.media.download import MediaDownloadError
from miniproto.peers import input_channel_from_peer, input_peer_from_peer
from miniproto.raw import functions, types
from miniproto.types import Media, Message, Peer

type AsyncFileReferenceRefresher = Callable[[object], Coroutine[Any, Any, object]]
type FileReferenceSource = (
    types.WebPage | types.Message | functions.ChannelsGetAdminLog | functions.PaymentsGetStarsTransactionsByID
)
type _Invoke = Callable[[object], Awaitable[object]]
type _Resolve = Callable[[Peer], Awaitable[Peer]]
type _File = types.Document | types.Photo
type _Location = types.InputDocumentFileLocation | types.InputPhotoFileLocation | types.InputDocument | types.InputPhoto
type _Key = tuple[bool, int, int]

_MESSAGE_RESULTS = frozenset(
    {
        "messages.messages",
        "messages.messagesSlice",
        "messages.channelMessages",
        "messages.dialogs",
        "messages.dialogsSlice",
        "messages.peerDialogs",
        "messages.savedDialogs",
        "messages.savedDialogsSlice",
        "messages.discussionMessage",
        "messages.forumTopics",
        "messages.quickReplies",
        "messages.searchResultsCalendar",
        "feed.feedMessages",
    }
)
_MESSAGE_UPDATES = frozenset(
    {
        "updateNewMessage",
        "updateNewChannelMessage",
        "updateEditMessage",
        "updateEditChannelMessage",
        "updateNewScheduledMessage",
        "updateQuickReplyMessage",
    }
)
_OTHER_UPDATES = frozenset(
    {
        "updateStory",
        "updateTheme",
        "updatePeerWallpaper",
        "updateChannelTooLong",
        "updateNewStickerSet",
        "updateMessagePoll",
        "updateShortMessage",
        "updateShortChatMessage",
        "updateWebPage",
        "updateChannelWebPage",
    }
)
_STORY_METHODS = frozenset(
    {"stories.getPinnedStories", "stories.getStoriesArchive", "stories.getStoriesByID", "stories.getAlbumStories"}
)
_FORWARD_RESULTS = {
    "stories.foundStories": "stories",
    "stories.storyViewsList": "views",
    "stories.storyReactionsList": "reactions",
    "stats.publicForwards": "forwards",
}
_OBSERVED_RESULTS = (
    _MESSAGE_RESULTS
    | _ASSET_RESULTS
    | frozenset(_FORWARD_RESULTS)
    | {
        "stories.stories",
        "stories.peerStories",
        "stories.allStories",
        "messages.chats",
        "messages.chatsSlice",
        "feed.forYouFeed",
    }
)
_MAX_ORIGINS = 4
_MAX_PROTECTED_PEERS = 4096
# A lookup must validate its own reply before Client.invoke can publish it as an ordinary result
_LOOKUP: ContextVar[ReferenceType[object] | None] = ContextVar("miniproto_file_lookup", default=None)


@dataclass(frozen=True, slots=True)
class _MessageSource:
    """Identify one message in its regular, scheduled or quick-reply namespace.

    Attributes:
        peer: Conversation containing the message.
        id: Message number within that conversation.
        shortcut: Optional quick-reply shortcut ID.
        scheduled: Whether to read this ID from the scheduled queue.
    """

    peer: types.PeerUser | types.PeerChannel | types.PeerChat
    id: int
    shortcut: int | None
    scheduled: bool


@dataclass(frozen=True, slots=True)
class _StorySource:
    """Identify a story by its owner and owner-local ID.

    Attributes:
        peer: Account or channel that owns the story.
        id: Story number within that peer's stories.
    """

    peer: Peer
    id: int


type _Source = _MessageSource | _StorySource | _AssetSource
type _Observation = tuple[_File, _Source, bool]


@dataclass(slots=True, repr=False)
class _Entry:
    """Store the most recent nonempty reference and a short list of distinct renewal routes.

    Attributes:
        reference: Last observed file reference, possibly empty before the first renewal.
        sources: Recently observed origins, newest first.
        lock: Created on demand to coordinate renewals of the same file.
    """

    reference: bytes
    sources: tuple[_Source, ...]
    lock: asyncio.Lock | None = None


def _raw_source(media: object) -> object:
    """Unwrap normalized values without retaining a full message in the cache.

    Args:
        media: Raw or normalized download input.
    """
    while isinstance(media, Media | Message):
        media = media.raw
    return media


def _protected_origin(source: _Source, result: object) -> bool:
    """Detect a protection change even when Telegram removed the attachment entirely.

    Args:
        source: Exact message or story origin being checked, or another type of read.
        result: Decoded response from that lookup.
    """
    if isinstance(source, _StorySource) and isinstance(result, types.StoriesStories):
        return any(
            isinstance(story, types.StoryItem) and story.id == source.id and _is_protected_media(story)
            for story in result.stories
        )
    if not isinstance(source, _MessageSource):
        return False
    return any(
        isinstance(message, (types.Message, types.MessageService))
        and message.id == source.id
        and message.peer_id == source.peer
        and getattr(message, "quick_reply_shortcut_id", None) == source.shortcut
        and (message.ttl_period or _is_protected_media(message))
        for message in getattr(result, "messages", ())
    )


async def _request(source: _Source, resolve: _Resolve, key: _Key) -> object:
    """Build the Telegram read that can renew one origin's file references.

    Args:
        source: Source descriptor retained by this login.
        resolve: Resolve the current login's access hash or minimal-peer context.
        key: File identity for requests requiring a specific document.
    """
    if isinstance(source, _MessageSource):
        peer = _peer(source.peer)
        if peer is None:
            raise NotFound("message has no addressable conversation")
        if source.scheduled:
            peer = peer if peer.kind == "chat" else await resolve(peer)
            return functions.MessagesGetScheduledMessages(peer=input_peer_from_peer(peer), id=(source.id,))
        if source.shortcut is not None:
            return functions.MessagesGetQuickReplyMessages(shortcut_id=source.shortcut, id=(source.id,), hash=0)
        ids = (types.InputMessageID(id=source.id),)
        if peer.kind == "channel":
            return functions.ChannelsGetMessages(channel=input_channel_from_peer(await resolve(peer)), id=ids)
        return functions.MessagesGetMessages(id=ids)
    if isinstance(source, _StorySource):
        owner = source.peer if source.peer.kind == "self" else await resolve(source.peer)
        return functions.StoriesGetStoriesByID(peer=input_peer_from_peer(owner), id=(source.id,))
    if isinstance(source, _PeerSource):
        return await source.request(resolve, key[1], key[2])
    return source


class FileReferenceCache:
    """Remember a bounded set of file origins within a single client login."""

    __slots__ = ("_blocked", "_capacity", "_entries", "_generation", "_overflow", "_pending_pages")

    def __init__(self, *, capacity: int = 1024) -> None:
        """Create an empty registry, allocating storage only after a relevant observation.

        Args:
            capacity: Maximum distinct file identities retained in memory.
        """
        if capacity <= 0:
            raise ValueError("file reference capacity must be positive")
        self._capacity = capacity
        self._entries: OrderedDict[_Key, _Entry] | None = None
        self._pending_pages: OrderedDict[tuple[int, int], _MessageSource] | None = None
        self._generation = 0
        self._blocked: set[Peer] | None = None
        self._overflow = False

    def clear(self) -> None:
        """Discard all login-bound state and invalidate outstanding refresh callbacks."""
        self._generation += 1
        self._entries = None
        self._pending_pages = None
        self._blocked = None
        self._overflow = False

    def _check_login(self, generation: int) -> None:
        """Reject a callback detached by a disconnect or account transition.

        Args:
            generation: Login generation captured when the operation began.
        """
        if generation != self._generation:
            raise ConnectionError("login changed during file reference refresh")

    def _protect(self, peer: Peer, enabled: bool) -> bool:
        """Track protection changes and signal whether any cached origins now need pruning.

        Args:
            peer: Chat, channel or private conversation whose protection state was observed.
            enabled: Whether messages in this conversation are protected.
        """
        if not enabled:
            if self._blocked:
                self._blocked.discard(peer)
            return False
        if self._blocked is None:
            self._blocked = set()
        if peer in self._blocked:
            return False
        if len(self._blocked) >= _MAX_PROTECTED_PEERS:
            # Forgetting a protected conversation could silently allow reuse
            self._overflow = True
            self._entries = None
            self._pending_pages = None
            return False
        self._blocked.add(peer)
        return True

    def _remove_protected(self) -> None:
        """Revoke cached origins once per batch of newly protected conversations."""
        blocked = self._blocked
        if not blocked:
            return
        if self._pending_pages:
            for key in [key for key, source in self._pending_pages.items() if _peer(source.peer) in blocked]:
                del self._pending_pages[key]
        if not self._entries:
            return
        revoked = [
            key
            for key, entry in self._entries.items()
            if any(
                (isinstance(origin, _MessageSource) and _peer(origin.peer) in blocked)
                or (isinstance(origin, (_StorySource, _PeerSource)) and origin.peer in blocked)
                for origin in entry.sources
            )
        ]
        for key in revoked:
            del self._entries[key]

    def observe_chats(self, chats: Iterable[object]) -> None:
        """Apply group and channel restrictions before indexing associated messages.

        Args:
            chats: Chat constructors accompanying the committed messages.
        """
        changed = False
        for chat in chats:
            if not self._blocked and not getattr(chat, "noforwards", False):
                continue
            if isinstance(chat, types.Channel) and (chat.noforwards or not chat.min):
                changed |= self._protect(Peer(id=chat.id, kind="channel"), chat.noforwards)
            elif isinstance(chat, types.Chat):
                changed |= self._protect(Peer(id=chat.id, kind="chat"), chat.noforwards)
        if changed:
            self._remove_protected()

    def is_protected(self, media: object) -> bool:
        """Check retained media flags and known conversation restrictions.

        Args:
            media: Raw or normalized download source.
        """
        if _is_protected_media(media):
            return True
        if not self._blocked and not self._overflow:
            return False
        if isinstance(media, Message) and (
            self._overflow or Peer(id=media.peer.id, kind=media.peer.kind) in (self._blocked or ())
        ):
            return True
        raw = _raw_source(media)
        if isinstance(raw, types.Message | types.StoryItem):
            peer = _peer(raw.peer_id if isinstance(raw, types.Message) else raw.from_id)
            return self._overflow or (peer is not None and peer in (self._blocked or ()))
        return False

    def _pending_page(self, source: _MessageSource, page_id: int) -> None:
        """Retain one unprotected message locator while Telegram generates its preview.

        Args:
            source: Ordinary message containing the pending preview.
            page_id: Telegram's stable preview ID, scoped to the corresponding update stream.
        """
        if not page_id or source.scheduled or source.shortcut is not None:
            return
        channel = source.peer.channel_id if isinstance(source.peer, types.PeerChannel) else 0
        key = (channel, page_id)
        if self._pending_pages is None:
            self._pending_pages = OrderedDict()
        self._pending_pages[key] = source
        self._pending_pages.move_to_end(key)
        if len(self._pending_pages) > self._capacity:
            self._pending_pages.popitem(last=False)

    def _edited_message(self, message: types.Message) -> None:
        """Discard superseded previews and revoke attachments when an edit makes their source private.

        Args:
            message: Updated ordinary message after counter and duplicate checks.
        """
        restricted = message.noforwards or message.ttl_period or getattr(message.media, "ttl_seconds", None)
        if not self._pending_pages and not (self._entries and restricted):
            return
        source = _MessageSource(message.peer_id, message.id, message.quick_reply_shortcut_id, False)
        if self._pending_pages:
            for key in [key for key, pending in self._pending_pages.items() if pending == source]:
                del self._pending_pages[key]
        if restricted and self._entries:
            for key in [key for key, entry in self._entries.items() if source in entry.sources]:
                del self._entries[key]

    def _message(self, message: object, scheduled: bool, observe_pages: bool = False) -> Iterator[_Observation]:
        """Associate files with the containing message and its precise namespace.

        Args:
            message: Raw message from a reply or committed update.
            scheduled: Whether the parent RPC or update identifies the scheduled queue.
            observe_pages: Record incomplete previews only for freshly observed ordinary messages.
        """
        if isinstance(message, types.Message):
            shortcut = message.quick_reply_shortcut_id
        elif isinstance(message, types.MessageService):
            shortcut = None
        else:
            return
        peer = message.peer_id
        if message.id <= 0 or getattr(type(peer), "QUALNAME", "") not in {"peerUser", "peerChat", "peerChannel"}:
            return
        protected = (
            self._overflow or bool(message.ttl_period) or (self._blocked is not None and _peer(peer) in self._blocked)
        )
        source = _MessageSource(peer, message.id, shortcut, scheduled)
        if isinstance(message, types.Message):
            protected |= message.noforwards
            if message.rich_message is not None and isinstance(message.rich_message, types.RichMessage):
                for file in _embedded_files(message.rich_message):
                    yield file, source, protected
            media = message.media
            if isinstance(media, types.MessageMediaDocument) and not media.alt_documents and media.video_cover is None:
                if isinstance(media.document, types.Document):
                    yield media.document, source, protected or bool(media.ttl_seconds)
            elif isinstance(media, types.MessageMediaPhoto) and media.video is None:
                if isinstance(media.photo, types.Photo):
                    yield media.photo, source, protected or bool(media.ttl_seconds)
            elif (
                observe_pages
                and isinstance(media, types.MessageMediaWebPage)
                and isinstance(media.webpage, types.WebPagePending)
            ):
                if not protected:
                    self._pending_page(source, media.webpage.id)
            elif media is not None:
                yield from self._attachments(media, source, protected)
        elif isinstance(
            message.action, types.MessageActionChatEditPhoto | types.MessageActionSuggestProfilePhoto
        ) and isinstance(message.action.photo, types.Photo):
            yield message.action.photo, source, protected
        elif isinstance(message.action, types.MessageActionPollAppendAnswer | types.MessageActionPollDeleteAnswer):
            answer = message.action.answer
            if isinstance(answer, types.PollAnswer) and answer.media is not None:
                yield from self._attachments(answer.media, source, protected)
        elif isinstance(message.action, types.MessageActionRequestedPeerSentMe):
            for shared in message.action.peers:
                if isinstance(
                    shared, (types.RequestedPeerUser, types.RequestedPeerChat, types.RequestedPeerChannel)
                ) and isinstance(shared.photo, types.Photo):
                    yield shared.photo, source, protected or bool(self._blocked and _peer(shared) in self._blocked)
        elif isinstance(
            message.action,
            (types.MessageActionBotAllowed, types.MessageActionSetChatWallPaper, types.MessageActionSetChatTheme),
        ):
            if isinstance(message.action, types.MessageActionBotAllowed):
                assets = _bot_app(message.action.app)
            elif isinstance(message.action, types.MessageActionSetChatWallPaper):
                assets = _wallpaper(message.action.wallpaper)
            else:
                assets = _theme(message.action.theme)
            for file, origin, restricted in assets:
                yield file, origin, protected or restricted
                yield file, source, protected or restricted
        if (
            message.reply_to is not None
            and isinstance(message.reply_to, types.MessageReplyHeader)
            and not message.reply_to.reply_to_ephemeral
            and message.reply_to.reply_media is not None
        ):
            reply = message.reply_to.reply_media
            if self._blocked and _peer(message.reply_to.reply_to_peer_id) in self._blocked:
                protected = True
            yield from self._attachments(reply, source, protected)

    def _attachments(self, media: object, source: _MessageSource, protected: bool) -> Iterator[_Observation]:
        """Associate nontrivial message media with their enclosing message or specific story.

        Args:
            media: Attachment, poll answer or quoted media from an eligible message.
            source: Containing message and its namespace.
            protected: Whether the containing message or conversation is restricted.
        """
        if isinstance(media, (types.MessageMediaDocument, types.MessageMediaPhoto)):
            protected = protected or bool(media.ttl_seconds)
            for file in _media_files(media):
                yield file, source, protected
            return
        for part in _media_parts(media):
            if isinstance(part, types.MessageMediaStory):
                if isinstance(part.story, types.StoryItem) and part.story.id == part.id:
                    for file, origin, restricted in self._story(part.story, _peer(part.peer), protected):
                        yield file, source, restricted
                        yield file, origin, restricted
                continue
            if isinstance(part, types.MessageMediaWebPage) and isinstance(part.webpage, types.WebPage):
                for file, origin, restricted in self._page_origins(part.webpage, protected):
                    if isinstance(origin, _StorySource):
                        yield file, source, restricted
                    yield file, origin, restricted
            for file in _media_files(part):
                yield file, source, protected or bool(getattr(part, "ttl_seconds", None))

    def _page_origins(self, page: types.WebPage, protected: bool) -> Iterator[_Observation]:
        """Identify preview assets with their own story owner or wallpaper ID, never the URL.

        Args:
            page: Complete website preview from a message or committed update.
            protected: Whether the enclosing conversation prohibits reuse.
        """
        for attribute in page.attributes or ():
            if (
                isinstance(attribute, types.WebPageAttributeStory)
                and isinstance(attribute.story, types.StoryItem)
                and attribute.story.id == attribute.id
            ):
                yield from self._story(attribute.story, _peer(attribute.peer), protected)
            elif isinstance(attribute, types.WebPageAttributeTheme) and isinstance(
                attribute.settings, types.ThemeSettings
            ):
                for file, origin, restricted in _wallpaper(attribute.settings.wallpaper):
                    yield file, origin, protected or restricted

    def _story(self, story: object, owner: Peer | None, protected: bool = False) -> Iterator[_Observation]:
        """Use an explicit story owner when available, falling back to the author's peer.

        Args:
            story: Raw story, possibly skipped or deleted.
            owner: Peer identified by the parent method or update.
            protected: Whether the enclosing message or conversation prohibits reuse.
        """
        if not isinstance(story, types.StoryItem) or story.id <= 0:
            return
        owner = owner or _peer(story.from_id)
        if owner is None:
            return
        source = _StorySource(owner, story.id)
        protected = (
            protected
            or self._overflow
            or _is_protected_media(story)
            or (self._blocked is not None and owner in self._blocked)
        )
        for part in _media_parts(story.media):
            for file in _media_files(part):
                yield file, source, protected or bool(getattr(part, "ttl_seconds", None))
        if isinstance(story.music, types.Document):
            yield story.music, source, protected

    def _incoming(self, request: object, result: Any, source: _Source | None = None) -> Iterator[_Observation]:
        """Visit only the media paths in selected layer-238 RPC results.

        Args:
            request: Inner method identifying any necessary parent context.
            result: Decoded response, excluding uncommitted Updates envelopes.
            source: Original lookup for peers resolved to Telegram's self alias.
        """
        name = getattr(type(result), "QUALNAME", "")
        if (
            request is not None
            and name
            and getattr(type(request), "RESULT_TYPE", None) != getattr(type(result), "RESULT_TYPE", None)
        ):
            return
        if chats := getattr(result, "chats", ()):
            self.observe_chats(chats)
        if name in _MESSAGE_RESULTS:
            method = getattr(type(request), "QUALNAME", "")
            scheduled = method in {"messages.getScheduledMessages", "messages.getScheduledHistory"}
            if scheduled:
                queue = _peer(getattr(request, "peer", None))
                if queue is None:
                    return
                for message in result.messages:
                    owner = _peer(getattr(message, "peer_id", None))
                    if owner == queue or (queue.kind == "self" and owner is not None and owner.kind == "user"):
                        yield from self._message(message, True)
                return
            if method == "messages.getQuickReplyMessages" and isinstance(
                request, functions.MessagesGetQuickReplyMessages
            ):
                for message in result.messages:
                    if isinstance(message, types.Message) and message.quick_reply_shortcut_id == request.shortcut_id:
                        yield from self._message(message, False)
                return
            if name == "messages.quickReplies":
                shortcuts = {item.shortcut_id for item in result.quick_replies if isinstance(item, types.QuickReply)}
                for message in result.messages:
                    if isinstance(message, types.Message) and message.quick_reply_shortcut_id in shortcuts:
                        yield from self._message(message, False)
                return
            # Text and ordinary reply headers without media need no per-message traverser
            message_type = types.Message
            for message in result.messages:
                if (
                    type(message) is message_type
                    and message.media is None
                    and message.rich_message is None
                    and (message.reply_to is None or getattr(message.reply_to, "reply_media", None) is None)
                ):
                    continue
                yield from self._message(message, False, source is None)
        elif name == "feed.forYouFeed":
            for item in result.items:
                if isinstance(item, types.FeedItemMessage):
                    yield from self._message(item.message, False, source is None)
                elif isinstance(item, types.FeedItemMessageGroup):
                    for message in item.messages:
                        yield from self._message(message, False, source is None)
        elif name in _FORWARD_RESULTS:
            for item in getattr(result, _FORWARD_RESULTS[name]):
                if isinstance(item, (types.FoundStory, types.PublicForwardStory)):
                    yield from self._story(item.story, _peer(item.peer))
                elif isinstance(item, (types.StoryReactionPublicRepost, types.StoryViewPublicRepost)):
                    yield from self._story(item.story, _peer(item.peer_id))
                elif isinstance(
                    item, (types.PublicForwardMessage, types.StoryReactionPublicForward, types.StoryViewPublicForward)
                ):
                    yield from self._message(item.message, False, source is None)
        elif name == "stories.stories" and getattr(type(request), "QUALNAME", "") in _STORY_METHODS:
            owner = _peer(getattr(request, "peer", None))
            if owner is not None and owner.kind == "self" and isinstance(source, _StorySource):
                owner = source.peer
            for story in result.stories:
                yield from self._story(story, owner)
        elif name in {"stories.peerStories", "stories.allStories"}:
            for group in (result.stories,) if name == "stories.peerStories" else result.peer_stories:
                if isinstance(group, types.PeerStories):
                    owner = _peer(group.peer)
                    for story in group.stories:
                        yield from self._story(story, owner)
        else:
            parent = None
            if name == "users.userFull" and isinstance(result.full_user, types.UserFull):
                user = result.full_user
                parent = Peer(id=user.id, kind="user")
                if self._protect(parent, user.noforwards_my_enabled or user.noforwards_peer_enabled):
                    self._remove_protected()
            elif name == "messages.chatFull":
                info = result.full_chat
                if isinstance(info, (types.ChannelFull, types.CommunityFull, types.ChatFull)):
                    parent = Peer(id=info.id, kind="chat" if isinstance(info, types.ChatFull) else "channel")
            restricted = bool(self._blocked and parent in self._blocked)
            if parent is not None:
                full = result.full_user if name == "users.userFull" else result.full_chat
                group = getattr(full, "stories", None)
                if isinstance(group, types.PeerStories):
                    owner = _peer(group.peer)
                    for story in group.stories:
                        yield from self._story(story, owner, restricted)
            for file, origin, protected in _assets(
                request, result, source if isinstance(source, _PeerSource) else None
            ):
                if self._blocked and isinstance(origin, _PeerSource) and origin.peer in self._blocked:
                    protected = True
                yield file, origin, restricted or protected

    def _remember(
        self, file: _File, source: _Source, protected: bool, *, hint: Literal["download", "partial"] | None = None
    ) -> _Entry | None:
        """Merge fresh observations without letting an old caller-provided object roll back a reference.

        Args:
            file: Telegram document or photo.
            source: Identifying fields for a safe read that can reproduce this file.
            protected: Whether the containing message, conversation or story prohibits reuse.
            hint: An attached download or partial update may supply an origin without trusted reference bytes. Partial updates lack the parent message's protection flags and cannot add sticker lookups.
        """
        document = file if isinstance(file, types.Document) else None
        key = (document is None, file.id, file.access_hash)
        entries = self._entries
        if protected or self._overflow:
            if entries:
                entries.pop(key, None)
            return None
        if not isinstance(file.file_reference, bytes) or len(file.file_reference) > MAX_FILE_REFERENCE_LENGTH:
            return None
        if entries is None:
            self._entries = entries = OrderedDict()
        entry = entries.get(key)
        sticker = (
            _sticker_source(document, source)
            if document is not None and document.attributes and hint != "partial"
            else None
        )
        sources = (source, sticker) if sticker is not None else (source,)
        if entry is None:
            entries[key] = entry = _Entry(b"" if hint is not None else file.file_reference, sources)
            if len(entries) > self._capacity:
                entries.popitem(last=False)
        else:
            entries.move_to_end(key)
            if hint is None and file.file_reference:
                entry.reference = file.file_reference
            if (
                hint is not None
                and isinstance(source, _MessageSource)
                and any(
                    isinstance(old, _MessageSource)
                    and old.scheduled
                    and old.id == source.id
                    and old.peer == source.peer
                    for old in entry.sources
                )
            ):
                return entry
            if entry.sources[: len(sources)] != sources:
                entry.sources = (*sources, *(old for old in entry.sources if old not in sources))[:_MAX_ORIGINS]
        return entry

    def observe(self, request: object, result: object) -> None:
        """Index a successful plain RPC result from the current login.

        Args:
            request: Unwrapped request. Business and takeout contexts are separate.
            result: Decoded Telegram response.
        """
        name = getattr(type(result), "QUALNAME", "")
        if name:
            if name not in _OBSERVED_RESULTS:
                return
        elif getattr(type(request), "QUALNAME", "") not in _VECTOR_METHODS or type(result) not in (tuple, list):
            return
        if request is not None and (lookup := _LOOKUP.get()) is not None and lookup() is request:
            return
        for observation in self._incoming(request, result):
            self._remember(*observation)

    def observe_short_sent(self, request: object, result: object, self_id: int | None = None) -> None:
        """Recover the origin of a committed short send without keeping the original request.

        Args:
            request: Original unwrapped ordinary send, providing the missing destination and protection flags.
            result: Short sent-message response accepted by the update manager.
            self_id: Current login's user ID for Saved Messages, when available.
        """
        if (
            not isinstance(result, types.UpdateShortSentMessage)
            or result.media is None
            or result.id <= 0
            or not isinstance(request, (functions.MessagesSendMedia, functions.MessagesSendMessage))
            or request.quick_reply_shortcut is not None
            or request.schedule_date is not None
            or request.schedule_repeat_period is not None
            or request.allow_paid_stars
            or request.allow_paid_floodskip
        ):
            return
        media = request.media if isinstance(request, functions.MessagesSendMedia) else None
        if isinstance(media, (types.InputMediaPaidMedia, types.InputMediaInvoice)):
            return
        target = request.peer
        if isinstance(target, (types.InputPeerUser, types.InputPeerUserFromMessage)):
            peer = types.PeerUser(user_id=target.user_id)
        elif isinstance(target, (types.InputPeerChannel, types.InputPeerChannelFromMessage)):
            peer = types.PeerChannel(channel_id=target.channel_id)
        elif isinstance(target, types.InputPeerChat):
            peer = types.PeerChat(chat_id=target.chat_id)
        elif isinstance(target, types.InputPeerSelf) and self_id is not None and self_id > 0:
            peer = types.PeerUser(user_id=self_id)
        else:
            return
        message = types.Message(
            id=result.id,
            peer_id=peer,
            date=result.date,
            message="",
            media=result.media,
            ttl_period=result.ttl_period,
            noforwards=request.noforwards or bool(getattr(media, "ttl_seconds", None)),
        )
        for observation in self._message(message, False, True):
            self._remember(*observation)

    def observe_update(self, update: Any) -> None:
        """Index one raw update after the update manager has ordered and committed it.

        Args:
            update: Individual Update or reconstructed raw Message, never an Updates envelope.
        """
        name = getattr(type(update), "QUALNAME", "")
        if name in _MESSAGE_UPDATES:
            message = update.message
        elif name in {"message", "messageService"}:
            message = update
        elif name in _OTHER_UPDATES:
            self._observe_other_update(name, update)
            return
        else:
            return
        if type(message) is types.Message:
            if name in {"updateEditMessage", "updateEditChannelMessage"} and (self._pending_pages or self._entries):
                self._edited_message(message)
            if (
                message.media is None
                and message.rich_message is None
                and (message.reply_to is None or getattr(message.reply_to, "reply_media", None) is None)
            ):
                return
        elif (
            isinstance(message, types.MessageService)
            and isinstance(message.action, types.MessageActionNoForwardsToggle)
            and (peer := _peer(message.peer_id)) is not None
            and self._protect(peer, message.action.new_value)
        ):
            self._remove_protected()
        if name == "updateQuickReplyMessage" and not getattr(message, "quick_reply_shortcut_id", None):
            return
        for observation in self._message(message, name == "updateNewScheduledMessage", True):
            self._remember(*observation)

    def _observe_other_update(self, name: str, update: Any) -> None:
        """Visit recognized updates outside the main message and edit streams.

        Args:
            name: Generated constructor name already checked by the dispatch gate.
            update: Individual committed event containing an eligible collection or attachment.
        """
        if name == "updateStory":
            for observation in self._story(update.story, _peer(update.peer)):
                self._remember(*observation)
        elif name == "updateTheme":
            self.observe(None, update.theme)
        elif name == "updatePeerWallpaper":
            if not self._blocked or _peer(update.peer) not in self._blocked:
                self.observe(None, update.wallpaper)
        elif name == "updateChannelTooLong" and isinstance(update.last_message, (types.Message, types.MessageService)):
            if (
                isinstance(update.last_message.peer_id, types.PeerChannel)
                and update.last_message.peer_id.channel_id == update.channel_id
            ):
                for observation in self._message(update.last_message, False, True):
                    self._remember(*observation)
        elif name == "updateNewStickerSet":
            self.observe(None, update.stickerset)
        elif name in {"updateWebPage", "updateChannelWebPage"}:
            page = update.webpage
            if not self._pending_pages or not isinstance(page, (types.WebPage, types.WebPageEmpty)):
                return
            channel = update.channel_id if name == "updateChannelWebPage" else 0
            if name == "updateChannelWebPage" and channel <= 0:
                return
            source = self._pending_pages.pop((channel, page.id), None)
            if source is None or not isinstance(page, types.WebPage):
                return
            protected = bool(self._blocked and _peer(source.peer) in self._blocked)
            for file in _webpage_files(page):
                self._remember(file, source, protected, hint="partial")
            for file, origin, restricted in self._page_origins(page, protected):
                if isinstance(origin, _StorySource):
                    self._remember(file, source, restricted, hint="partial")
        elif name in {"updateShortMessage", "updateShortChatMessage"}:
            if not isinstance(update.reply_to, types.MessageReplyHeader) or update.reply_to.reply_media is None:
                return
            peer = (
                types.PeerUser(user_id=update.user_id)
                if name == "updateShortMessage"
                else types.PeerChat(chat_id=update.chat_id)
            )
            abbreviated = types.Message(
                id=update.id,
                peer_id=peer,
                date=update.date,
                message="",
                reply_to=update.reply_to,
                ttl_period=update.ttl_period,
            )
            for file, origin, restricted in self._message(abbreviated, False):
                if isinstance(origin, _MessageSource):
                    self._remember(file, origin, restricted, hint="partial")
        elif name == "updateMessagePoll":
            if (
                not isinstance(update.peer, (types.PeerUser, types.PeerChat, types.PeerChannel))
                or not update.msg_id
                or update.msg_id < 0
            ):
                return
            if isinstance(update.poll, types.Poll) and update.poll.id != update.poll_id:
                return
            source = _MessageSource(update.peer, update.msg_id, None, False)
            protected = bool(self._blocked and _peer(update.peer) in self._blocked)
            # The update omits the message's noforwards flag, require the parent read before using any new bytes
            for file, origin, restricted in self._attachments(update, source, protected):
                if isinstance(origin, _MessageSource):
                    self._remember(file, origin, restricted, hint="partial")

    def _check_protection(self, peer: Peer | None, chats: Iterable[object] = ()) -> None:
        """Check an explicit read against known and newly returned protection without publishing its contents.

        Args:
            peer: Conversation associated with this source, if any.
            chats: Chat constructors in the response to the explicit read.
        """
        if self._overflow or (self._blocked and peer in self._blocked):
            raise MediaDownloadError("protected sources cannot renew file references")
        if peer is not None and peer.kind == "channel":
            for chat in chats:
                if isinstance(chat, types.Channel) and chat.id == peer.id and chat.noforwards:
                    raise MediaDownloadError("protected channels cannot renew file references")

    def explicit_refresher(
        self, source: FileReferenceSource, invoke: _Invoke, resolve: _Resolve
    ) -> AsyncFileReferenceRefresher:
        """Prepare a single explicit Telegram lookup without registering a reusable file origin.

        Args:
            source: A raw webpage, revealed paid message, single admin event getter or single transaction getter.
            invoke: Current client's Telegram read path.
            resolve: Current client's peer resolver for an already revealed paid message.
        """
        from miniproto.media._reference_lookups import _explicit_lookup, _ExplicitLookup, _file_key

        pending: _ExplicitLookup | None = _explicit_lookup(source)
        self._check_protection(pending.peer)
        generation = self._generation

        async def refresh(location: object) -> object:
            """Consume this locator before the first await and release it even on cancellation.

            Args:
                location: Rejected document or photo location, including its selected thumbnail.
            """
            nonlocal pending
            lookup, pending = pending, None
            self._check_login(generation)
            if not isinstance(location, (types.InputDocumentFileLocation, types.InputPhotoFileLocation)):
                raise TypeError("expected a document or photo file location")
            key = _file_key(location)
            if lookup is None or (lookup.keys is not None and key not in lookup.keys):
                return location
            self._check_protection(lookup.peer)
            try:
                request = await lookup.getter(resolve)
                self._check_login(generation)
                self._check_protection(lookup.peer)
                token = _LOOKUP.set(ref(request))
                try:
                    result = await invoke(request)
                finally:
                    _LOOKUP.reset(token)
            except (BadRequest, Forbidden, NotFound) as exc:
                self._check_login(generation)
                if exc.message == "CHAT_FORWARDS_RESTRICTED":
                    raise MediaDownloadError("the refreshed source is now protected") from None
                return location
            self._check_login(generation)
            self._check_protection(lookup.peer, getattr(result, "chats", ()))
            for file in lookup.files(self, result):
                if (isinstance(file, types.Photo), file.id, file.access_hash) != key:
                    continue
                reference = file.file_reference
                if (
                    isinstance(reference, bytes)
                    and 0 < len(reference) <= MAX_FILE_REFERENCE_LENGTH
                    and reference != location.file_reference
                ):
                    return replace(cast(Any, location), file_reference=reference)
            return location

        return refresh

    def refresher(self, media: object, invoke: _Invoke, resolve: _Resolve) -> AsyncFileReferenceRefresher | None:
        """Bind the download's retained source and login to a one-shot renewal callback.

        Args:
            media: Original raw or normalized media, detached location or local file ID.
            invoke: Current client's ordinary read RPC path.
            resolve: Current client's peer resolver.
        """
        if self.is_protected(media):
            return None
        raw = _raw_source(media)
        if getattr(raw, "ttl_period", None):
            return None
        if not self._entries and getattr(type(raw), "QUALNAME", "") not in {
            "message",
            "storyItem",
            "document",
            "messageMediaDocument",
        }:
            return None
        generation = self._generation

        async def refresh(location: object) -> object:
            """Renew only the exact file and variant selected by this download.

            Args:
                location: Rejected file location including its original thumbnail.
            """
            self._check_login(generation)
            if not isinstance(location, types.InputDocumentFileLocation | types.InputPhotoFileLocation):
                return location
            if self.is_protected(media):
                raise MediaDownloadError("the source is now protected")
            observations: Iterable[_Observation] = ()
            if isinstance(raw, types.Message):
                observations = self._message(raw, False)
            elif isinstance(raw, types.StoryItem):
                observations = self._story(raw, None)
            elif isinstance(raw, types.Document | types.MessageMediaDocument):
                document = raw.document if isinstance(raw, types.MessageMediaDocument) else raw
                if isinstance(document, types.Document) and (sticker := _sticker_source(document)) is not None:
                    observations = ((document, sticker, False),)
            for file, source, protected in observations:
                if (
                    file.id == location.id
                    and file.access_hash == location.access_hash
                    and isinstance(file, types.Photo) == isinstance(location, types.InputPhotoFileLocation)
                ):
                    self._remember(file, source, protected, hint="download")
                    break
            return await self._renew(location, invoke, resolve, generation)

        return refresh

    async def renew_location(self, location: _Location, invoke: _Invoke, resolve: _Resolve) -> _Location:
        """Renew one rejected input without recursively retrying the lookup that owns its lock.

        Args:
            location: Original download location or outgoing document or photo.
            invoke: Current client's read-only lookup path.
            resolve: Current client's peer resolver.
        """
        if _LOOKUP.get() is not None:
            return location
        return await self._renew(location, invoke, resolve, self._generation)

    async def refresh_media(self, media: object, invoke: _Invoke, resolve: _Resolve) -> object:
        """Renew a single unambiguous reusable send, returning the identical object on a miss.

        Args:
            media: Input media rejected by Telegram.
            invoke: Read-only refresh request dispatcher.
            resolve: Current client's peer resolver.
        """
        if (
            isinstance(media, types.InputMediaDocument)
            and isinstance(media.id, types.InputDocument)
            and media.video_cover is None
        ) or (
            isinstance(media, types.InputMediaPhoto) and isinstance(media.id, types.InputPhoto) and media.video is None
        ):
            target = media.id
        else:
            return media
        renewed = await self.renew_location(target, invoke, resolve)
        return replace(cast(Any, media), id=renewed) if renewed is not target else media

    def _restricted(self, key: _Key, location: _Location) -> _Location:
        """Invalidate the file and prevent download or send retries from another origin.

        Args:
            key: Identity whose source became protected during renewal.
            location: Stale location or input media ID that must remain unchanged.
        """
        if self._entries:
            self._entries.pop(key, None)
        if isinstance(location, types.InputPhotoFileLocation | types.InputDocumentFileLocation):
            raise MediaDownloadError("the refreshed source is now protected")
        return location

    async def _renew(self, location: _Location, invoke: _Invoke, resolve: _Resolve, generation: int) -> _Location:
        """Try each known source once and replace only the rejected reference bytes.

        Args:
            location: Original download location or outgoing document or photo.
            invoke: Read-only refresh request dispatcher.
            resolve: Current client's peer resolver.
            generation: Login captured when the operation began.
        """
        photo = isinstance(location, types.InputPhotoFileLocation | types.InputPhoto)
        key = (photo, location.id, location.access_hash)
        entry = self._entries.get(key) if self._entries else None
        if entry is None:
            return location
        if entry.lock is None:
            entry.lock = asyncio.Lock()
        async with entry.lock:
            self._check_login(generation)
            if not self._entries or self._entries.get(key) is not entry:
                return location
            if entry.reference and entry.reference != location.file_reference:
                self._entries.move_to_end(key)
                return replace(cast(Any, location), file_reference=entry.reference)
            changed = False
            for source in entry.sources:
                if not self._entries or self._entries.get(key) is not entry:
                    return location
                try:
                    request = await _request(source, resolve, key)
                    self._check_login(generation)
                    if not self._entries or self._entries.get(key) is not entry:
                        return location
                    token = _LOOKUP.set(ref(request))
                    try:
                        result = await invoke(request)
                    finally:
                        _LOOKUP.reset(token)
                except (BadRequest, Forbidden, NotFound) as exc:
                    self._check_login(generation)
                    if exc.message == "CHAT_FORWARDS_RESTRICTED":
                        if self._entries:
                            self._entries.pop(key, None)
                        return location
                    continue
                self._check_login(generation)
                if _protected_origin(source, result):
                    return self._restricted(key, location)
                found = matching = False
                for file, origin, protected in self._incoming(request, result, source):
                    if source != origin:
                        continue
                    found = True
                    if (isinstance(file, types.Photo), file.id, file.access_hash) != key:
                        continue
                    if protected:
                        return self._restricted(key, location)
                    if not self._entries or self._entries.get(key) is not entry:
                        return location
                    matching = True
                    if not file.file_reference or file.file_reference == location.file_reference:
                        continue
                    if self._remember(file, source, False) is not None:
                        return replace(cast(Any, location), file_reference=file.file_reference)
                changed |= found and not matching and isinstance(source, _MessageSource | _StorySource)
            if changed and isinstance(location, types.InputPhotoFileLocation | types.InputDocumentFileLocation):
                raise MediaDownloadError("file identity changed during reference refresh")
            return location
