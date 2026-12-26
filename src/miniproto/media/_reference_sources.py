"""Allowlisted read-only Telegram origins for file-reference renewal outside message histories."""

from __future__ import annotations

from collections.abc import Awaitable, Callable, Iterable, Iterator
from dataclasses import dataclass
from typing import Any, Literal

from miniproto.errors import NotFound
from miniproto.peers import input_channel_from_peer, input_peer_from_peer, input_user_from_peer
from miniproto.raw import functions, types
from miniproto.types import Peer

type _File = types.Document | types.Photo

# These are local traversal limits for nested MessageMedia, not limits on a Telegram history page
_MAX_POLL_DEPTH = 8
_MAX_POLL_PARTS = 1024


def _peer(raw: Any) -> Peer | None:
    """Keep only the typed peer ID, resolving access credentials at the time of use.

    Args:
        raw: Peer, InputPeer, InputUser or RequestedPeer received with a file.
    """
    name = getattr(type(raw), "QUALNAME", "")
    if name in {
        "peerUser",
        "inputPeerUser",
        "inputPeerUserFromMessage",
        "inputUser",
        "inputUserFromMessage",
        "requestedPeerUser",
    }:
        return Peer(id=raw.user_id, kind="user")
    if name in {"peerChannel", "inputPeerChannel", "inputPeerChannelFromMessage", "requestedPeerChannel"}:
        return Peer(id=raw.channel_id, kind="channel")
    if name in {"peerChat", "inputPeerChat", "requestedPeerChat"}:
        return Peer(id=raw.chat_id, kind="chat")
    if name in {"inputPeerSelf", "inputUserSelf"}:
        return Peer(id=0, kind="self")
    return None


def _media_files(media: object) -> Iterator[_File]:
    """Visit direct attachments and their independently addressable media variants.

    Args:
        media: Media container from a message, reply header or story.
    """
    if isinstance(media, types.MessageMediaDocument):
        if isinstance(media.document, types.Document):
            yield media.document
        if isinstance(media.video_cover, types.Photo):
            yield media.video_cover
        for item in media.alt_documents or ():
            if isinstance(item, types.Document):
                yield item
    elif isinstance(media, types.MessageMediaPhoto):
        if isinstance(media.photo, types.Photo):
            yield media.photo
        if isinstance(media.video, types.Document):
            yield media.video
    elif isinstance(media, types.MessageMediaWebPage) and isinstance(media.webpage, types.WebPage):
        yield from _webpage_files(media.webpage)
    elif isinstance(media, types.MessageMediaGame) and isinstance(media.game, types.Game):
        if isinstance(media.game.photo, types.Photo):
            yield media.game.photo
        if isinstance(media.game.document, types.Document):
            yield media.game.document


def _webpage_files(webpage: types.WebPage) -> Iterator[_File]:
    """Visit preview and Instant View assets without following links or nested stories.

    Args:
        webpage: A complete Telegram link preview.
    """
    if isinstance(webpage.photo, types.Photo):
        yield webpage.photo
    if isinstance(webpage.document, types.Document):
        yield webpage.document
    if isinstance(webpage.cached_page, types.Page):
        yield from _embedded_files(webpage.cached_page)
    for attribute in webpage.attributes or ():
        if isinstance(attribute, types.WebPageAttributeTheme):
            yield from (document for document in attribute.documents or () if isinstance(document, types.Document))
            if isinstance(attribute.settings, types.ThemeSettings):
                wallpaper = attribute.settings.wallpaper
                if isinstance(wallpaper, types.WallPaper) and isinstance(wallpaper.document, types.Document):
                    yield wallpaper.document
        elif isinstance(attribute, types.WebPageAttributeStickerSet):
            yield from (document for document in attribute.stickers if isinstance(document, types.Document))
        elif isinstance(attribute, types.WebPageAttributeStarGiftCollection):
            # Only the preview's document vector, never a StarGift or a transaction
            yield from (document for document in attribute.icons if isinstance(document, types.Document))


def _embedded_files(page: types.Page | types.RichMessage) -> Iterator[_File]:
    """Read the explicit file vectors, leaving the page block tree untouched.

    Args:
        page: Instant View page or rich message with a separate asset table.
    """
    yield from (photo for photo in page.photos if isinstance(photo, types.Photo))
    yield from (document for document in page.documents if isinstance(document, types.Document))


def _poll_media(poll: object, results: object, attached: object = None) -> Iterator[object]:
    """Select the three explicit MessageMedia paths of a poll.

    Args:
        poll: Current poll, if supplied with this update.
        results: Poll result that may include a revealed solution.
        attached: Optional attachment belonging to the whole poll.
    """
    if isinstance(poll, types.Poll):
        for answer in poll.answers:
            if isinstance(answer, types.PollAnswer) and answer.media is not None:
                yield answer.media
    if isinstance(results, types.PollResults) and results.solution_media is not None:
        yield results.solution_media
    if attached is not None:
        yield attached


def _media_parts(media: object) -> Iterator[object]:
    """Flatten only poll attachments with bounded depth and work, in Telegram field order.

    Args:
        media: MessageMedia from an eligible message, reply, preview, story or template, or a committed poll update.
    """
    if not isinstance(media, (types.MessageMediaPoll, types.UpdateMessagePoll)):
        if media is not None:
            yield media
        return
    pending = [_poll_media(media.poll, media.results, getattr(media, "attached_media", None))]
    remaining = _MAX_POLL_PARTS
    while pending and remaining:
        part = next(pending[-1], None)
        if part is None:
            pending.pop()
            continue
        remaining -= 1
        if isinstance(part, types.MessageMediaPoll):
            if len(pending) < _MAX_POLL_DEPTH:
                pending.append(_poll_media(part.poll, part.results, part.attached_media))
        else:
            yield part


def _builtin_sticker_set(target: object) -> bool:
    """Recognize generated built-in sticker locators with no payload or a bounded dice emoji.

    Args:
        target: Candidate InputStickerSet taken from a sticker or custom emoji.
    """
    if isinstance(target, types.InputStickerSetDice):
        return 0 < len(target.emoticon) <= 64
    cls = type(target)
    return (
        getattr(cls, "RESULT_TYPE", "") == "InputStickerSet"
        and cls is not types.InputStickerSetEmpty
        and not getattr(cls, "TL_FIELDS", None)
        and types.NAME_MAP.get(getattr(cls, "QUALNAME", "")) is cls
    )


def _sticker_source(document: types.Document, existing: object = None) -> functions.MessagesGetStickerSet | None:
    """Extract an additional bounded sticker-set locator without retaining document attributes.

    Args:
        document: Telegram document that may be a sticker or custom emoji.
        existing: A collection already associated with the file, to avoid duplicating its getter.
    """
    for attribute in document.attributes:
        if not isinstance(attribute, (types.DocumentAttributeSticker, types.DocumentAttributeCustomEmoji)):
            continue
        target = attribute.stickerset
        if (
            isinstance(target, types.InputStickerSetID)
            or (isinstance(target, types.InputStickerSetShortName) and 0 < len(target.short_name) <= 128)
            or _builtin_sticker_set(target)
        ):
            if isinstance(existing, functions.MessagesGetStickerSet) and existing.stickerset == target:
                return None
            return functions.MessagesGetStickerSet(stickerset=target, hash=0)
    return None


_STICKER_LISTS = frozenset(
    {"messages.stickers", "messages.recentStickers", "messages.favedStickers", "messages.foundStickers"}
)
_COVERED_SETS = frozenset(
    {
        "messages.featuredStickers",
        "messages.archivedStickers",
        "messages.stickerSetInstallResultArchive",
        "messages.foundStickerSets",
        "messages.myStickers",
    }
)
_VECTOR_METHODS = frozenset({"messages.getAttachedStickers", "account.getMultiWallPapers", "bots.getPreviewMedias"})
_ASSET_RESULTS = (
    _STICKER_LISTS
    | _COVERED_SETS
    | {
        "messages.stickerSet",
        "messages.savedGifs",
        "account.savedRingtones",
        "account.savedRingtoneConverted",
        "photos.photo",
        "photos.photos",
        "photos.photosSlice",
        "document",
        "users.userFull",
        "messages.chatFull",
        "wallPaper",
        "account.wallPapers",
        "theme",
        "account.themes",
        "account.chatThemes",
        "messages.availableEffects",
        "messages.availableReactions",
        "help.premiumPromo",
        "messages.botApp",
        "bots.previewInfo",
        "botPreviewMedia",
        "attachMenuBots",
        "attachMenuBotsBot",
        "stories.albums",
        "storyAlbum",
        "users.savedMusic",
        "ephemeral.welcomeMessages",
    }
)
_REACTION_FILES = (
    "static_icon",
    "appear_animation",
    "select_animation",
    "activate_animation",
    "effect_animation",
    "around_animation",
    "center_icon",
)


@dataclass(frozen=True, slots=True)
class _PeerSource:
    """Identify a peer-based lookup without retaining arbitrary request parameters.

    Attributes:
        kind: Exact collection or entity that supplied the attachment.
        peer: Peer ID and category, resolved just before the read.
        item_id: Specific profile photo, story album or welcome template, when applicable.
        language: Language of a bot preview collection, otherwise empty.
    """

    kind: Literal[
        "gallery",
        "userFull",
        "chatFull",
        "channelFull",
        "communityFull",
        "album",
        "preview",
        "previewInfo",
        "attachMenuBot",
        "music",
        "welcome",
    ]
    peer: Peer
    item_id: int = 0
    language: str = ""

    async def request(self, resolve: Callable[[Peer], Awaitable[Peer]], file_id: int, access_hash: int) -> object:
        """Resolve this peer using the current login and build a read-only request.

        Args:
            resolve: Current client's peer resolver.
            file_id: Rejected file's ID for the saved-music query.
            access_hash: Rejected file's hash for the saved-music query.
        """
        if self.kind == "chatFull":
            return functions.MessagesGetFullChat(chat_id=self.peer.id)
        peer = self.peer if self.peer.kind in {"self", "chat"} else await resolve(self.peer)
        if self.kind in {"channelFull", "communityFull"}:
            return functions.ChannelsGetFullChannel(channel=input_channel_from_peer(peer))
        if self.kind == "album":
            return functions.StoriesGetAlbums(peer=input_peer_from_peer(peer), hash=0)
        if self.kind == "welcome":
            return functions.EphemeralGetWelcomeMessages(peer=input_peer_from_peer(peer), hash=0)
        user = input_user_from_peer(peer)
        if self.kind == "gallery":
            return functions.PhotosGetUserPhotos(user_id=user, offset=-1, max_id=self.item_id, limit=1)
        if self.kind == "userFull":
            return functions.UsersGetFullUser(id=user)
        if self.kind == "preview":
            return functions.BotsGetPreviewMedias(bot=user)
        if self.kind == "previewInfo":
            return functions.BotsGetPreviewInfo(bot=user, lang_code=self.language)
        if self.kind == "attachMenuBot":
            return functions.MessagesGetAttachMenuBot(bot=user)
        if self.kind == "music":
            track = types.InputDocument(id=file_id, access_hash=access_hash, file_reference=b"")
            return functions.UsersGetSavedMusicByID(id=user, documents=(track,))
        raise NotFound("unknown file reference collection")


type _AssetSource = (
    _PeerSource
    | functions.MessagesGetStickerSet
    | functions.MessagesGetSavedGifs
    | functions.AccountGetSavedRingtones
    | functions.MessagesGetDocumentByHash
    | functions.AccountGetWallPaper
    | functions.AccountGetTheme
    | functions.MessagesGetAvailableEffects
    | functions.MessagesGetAvailableReactions
    | functions.HelpGetPremiumPromo
    | functions.MessagesGetBotApp
)
type _Asset = tuple[_File, _AssetSource, bool]


def _asset_files(source: _AssetSource, files: Iterable[object], protected: bool = False) -> Iterator[_Asset]:
    """Filter empty and optional constructors before sharing a collection origin.

    Args:
        source: Read-only collection lookup.
        files: Direct document or photo fields from the response.
        protected: Whether the containing object prohibits reuse.
    """
    for file in files:
        if isinstance(file, (types.Photo, types.Document)):
            yield file, source, protected


def _media_assets(source: _AssetSource, media: object, protected: bool = False) -> Iterator[_Asset]:
    """Apply attachment-specific protection inside a collection's eligible media.

    Args:
        source: Metadata lookup for the containing collection.
        media: Exact media field to visit.
        protected: Whether the container is protected.
    """
    for part in _media_parts(media):
        yield from _asset_files(source, _media_files(part), protected or bool(getattr(part, "ttl_seconds", None)))


def _wallpaper(wallpaper: object) -> Iterator[_Asset]:
    """Extract the wallpaper's own locator, excluding color-only backgrounds.

    Args:
        wallpaper: Potential wallpaper constructor.
    """
    if isinstance(wallpaper, types.WallPaper) and isinstance(wallpaper.document, types.Document):
        target = types.InputWallPaper(id=wallpaper.id, access_hash=wallpaper.access_hash)
        yield wallpaper.document, functions.AccountGetWallPaper(wallpaper=target), False


def _theme(theme: object, theme_format: str = "") -> Iterator[_Asset]:
    """Associate a theme and any wallpaper variants with their available refresh routes.

    Args:
        theme: Full theme or per-chat theme settings.
        theme_format: Bounded format originally selected by the application, if provided.
    """
    source = None
    if isinstance(theme, types.Theme):
        target = types.InputTheme(id=theme.id, access_hash=theme.access_hash)
        source = functions.AccountGetTheme(theme=target, format=theme_format)
        if isinstance(theme.document, types.Document):
            yield theme.document, source, False
        settings = theme.settings or ()
    elif isinstance(theme, types.ChatThemeUniqueGift):
        settings = theme.theme_settings
    else:
        return
    for setting in settings:
        if isinstance(setting, types.ThemeSettings):
            for file, origin, protected in _wallpaper(setting.wallpaper):
                if source is not None:
                    yield file, source, protected
                yield file, origin, protected


def _bot_app(app: object) -> Iterator[_Asset]:
    """Read Mini App metadata without launching it or requesting permissions.

    Args:
        app: Mini App descriptor, possibly unchanged.
    """
    if isinstance(app, types.BotApp):
        target = types.InputBotAppID(id=app.id, access_hash=app.access_hash)
        yield from _asset_files(functions.MessagesGetBotApp(app=target, hash=0), (app.photo, app.document))


def _bot_info(info: object, parent: _PeerSource) -> Iterator[_Asset]:
    """Keep bot descriptions tied to the parent profile or group.

    Args:
        info: Bot metadata attached to a full user or chat.
        parent: Exact full-info request that carried this description.
    """
    if not isinstance(info, types.BotInfo):
        return
    files = (info.description_photo, info.description_document)
    yield from _asset_files(parent, files)
    if info.user_id is not None:
        bot = _PeerSource("userFull", Peer(id=info.user_id, kind="user"))
        if bot != parent:
            yield from _asset_files(bot, files)


def _full_info(info: object) -> Iterator[_Asset]:
    """Collect direct assets from full profiles, chats, channels and communities.

    Args:
        info: Full peer metadata. Linked peers and message histories are not retained.
    """
    if isinstance(info, types.UserFull):
        peer = Peer(id=info.id, kind="user")
        source = _PeerSource("userFull", peer)
        yield from _asset_files(source, (info.personal_photo, info.profile_photo, info.fallback_photo))
        yield from _bot_info(info.bot_info, source)
        if isinstance(info.saved_music, types.Document):
            yield info.saved_music, source, False
            yield info.saved_music, _PeerSource("music", peer), False
        if isinstance(info.business_intro, types.BusinessIntro):
            yield from _asset_files(source, (info.business_intro.sticker,))
        for file, origin, protected in _theme(info.theme):
            yield file, source, protected
            yield file, origin, protected
        for file, origin, protected in _wallpaper(info.wallpaper):
            yield file, source, protected
            yield file, origin, protected
    elif isinstance(info, (types.ChatFull, types.ChannelFull, types.CommunityFull)):
        if isinstance(info, types.ChatFull):
            source = _PeerSource("chatFull", Peer(id=info.id, kind="chat"))
        elif isinstance(info, types.ChannelFull):
            source = _PeerSource("channelFull", Peer(id=info.id, kind="channel"))
            for file, origin, protected in _wallpaper(info.wallpaper):
                yield file, source, protected
                yield file, origin, protected
        else:
            source = _PeerSource("communityFull", Peer(id=info.id, kind="channel"))
        yield from _asset_files(source, (info.chat_photo,))
        if not isinstance(info, types.CommunityFull):
            for bot in info.bot_info or ():
                yield from _bot_info(bot, source)


def _sticker_sets(request: object, groups: Iterable[Any]) -> Iterator[_Asset]:
    """Index full and covered sticker sets with stable IDs or a verified short name.

    Args:
        request: Original request for validating short-name lookups.
        groups: Sticker sets or cover groups accompanying a list response.
    """
    for group in groups:
        if isinstance(group, (types.MessagesStickerSet, types.StickerSetFullCovered)):
            documents = group.documents
        elif isinstance(group, types.StickerSetMultiCovered):
            documents = group.covers
        elif isinstance(group, types.StickerSetCovered):
            documents = (group.cover,)
        else:
            continue
        if not isinstance(group.set, types.StickerSet):
            continue
        target: object = types.InputStickerSetID(id=group.set.id, access_hash=group.set.access_hash)
        if isinstance(request, functions.MessagesGetStickerSet) and (
            (
                isinstance(request.stickerset, types.InputStickerSetShortName)
                and 0 < len(request.stickerset.short_name) <= 128
                and request.stickerset.short_name.casefold() == group.set.short_name.casefold()
            )
            or _builtin_sticker_set(request.stickerset)
        ):
            target = request.stickerset
        yield from _asset_files(functions.MessagesGetStickerSet(stickerset=target, hash=0), documents)


def _original_peer(raw: object, expected: _PeerSource | None) -> Peer | None:
    """Preserve the numeric owner of a lookup that resolved to Telegram's self alias.

    Args:
        raw: Peer or user parameter from the request.
        expected: Known source for the outgoing renewal, if any.
    """
    peer = _peer(raw)
    if peer is not None and peer.kind == "self" and expected is not None:
        return expected.peer
    return peer


def _assets(request: Any, result: Any, expected: _PeerSource | None = None) -> Iterator[_Asset]:
    """Visit recognized non-message results using their layer-238 parent context.

    Args:
        request: Original method supplying required peer, format or language parameters.
        result: Decoded response with a recognized constructor or vector return type.
        expected: Known source when a numeric peer resolved to an input self alias.
    """
    name = getattr(type(result), "QUALNAME", "")
    method = getattr(type(request), "QUALNAME", "")
    if name == "messages.stickerSet":
        yield from _sticker_sets(request, (result,))
    elif name in _COVERED_SETS:
        yield from _sticker_sets(request, result.sets)
    elif method == "messages.getAttachedStickers" and isinstance(result, (tuple, list)):
        yield from _sticker_sets(request, result)
    elif name in _STICKER_LISTS:
        for document in result.stickers:
            if isinstance(document, types.Document) and (stickers := _sticker_source(document)) is not None:
                yield document, stickers, False
    elif name in {"photos.photos", "photos.photosSlice"} and method == "photos.getUserPhotos":
        user = _original_peer(request.user_id, expected)
        if user is not None:
            for photo in result.photos:
                if isinstance(photo, types.Photo):
                    yield photo, _PeerSource("gallery", user, photo.id), False
    elif name == "photos.photo" and isinstance(result.photo, types.Photo):
        if method in {"photos.updateProfilePhoto", "photos.uploadProfilePhoto"}:
            user = _peer(request.bot) if request.bot is not None else Peer(id=0, kind="self")
        elif method == "photos.uploadContactProfilePhoto":
            user = _original_peer(request.user_id, expected)
        else:
            return
        if user is not None:
            yield result.photo, _PeerSource("gallery", user, result.photo.id), False
    elif name == "users.userFull":
        yield from _full_info(result.full_user)
    elif name == "messages.chatFull":
        yield from _full_info(result.full_chat)
    elif name == "messages.savedGifs":
        yield from _asset_files(functions.MessagesGetSavedGifs(hash=0), result.gifs)
    elif name == "account.savedRingtones":
        yield from _asset_files(functions.AccountGetSavedRingtones(hash=0), result.ringtones)
    elif name == "account.savedRingtoneConverted":
        yield from _asset_files(functions.AccountGetSavedRingtones(hash=0), (result.document,))
    elif name == "document":
        if method == "account.uploadRingtone":
            yield result, functions.AccountGetSavedRingtones(hash=0), False
        elif (
            isinstance(request, functions.MessagesGetDocumentByHash)
            and isinstance(request.sha256, bytes)
            and len(request.sha256) == 32
            and len(request.mime_type) <= 255
        ):
            yield result, request, False
    elif name == "wallPaper":
        yield from _wallpaper(result)
    elif name == "account.wallPapers" or (method == "account.getMultiWallPapers" and isinstance(result, (tuple, list))):
        for wallpaper in result.wallpapers if name else result:
            yield from _wallpaper(wallpaper)
    elif name in {"theme", "account.themes", "account.chatThemes"}:
        theme_format = getattr(request, "format", "")
        if not isinstance(theme_format, str) or len(theme_format) > 64:
            theme_format = ""
        for theme in (result,) if name == "theme" else result.themes:
            yield from _theme(theme, theme_format)
    elif name == "help.premiumPromo":
        yield from _asset_files(functions.HelpGetPremiumPromo(), result.videos)
    elif name == "messages.availableEffects":
        yield from _asset_files(functions.MessagesGetAvailableEffects(hash=0), result.documents)
    elif name == "messages.availableReactions":
        reactions = functions.MessagesGetAvailableReactions(hash=0)
        for reaction in result.reactions:
            if isinstance(reaction, types.AvailableReaction):
                yield from _asset_files(reactions, (getattr(reaction, field) for field in _REACTION_FILES))
    elif name == "messages.botApp":
        yield from _bot_app(result.app)
    elif name in {"attachMenuBots", "attachMenuBotsBot"}:
        for bot in result.bots if name == "attachMenuBots" else (result.bot,):
            if isinstance(bot, types.AttachMenuBot):
                menu = _PeerSource("attachMenuBot", Peer(id=bot.bot_id, kind="user"))
                yield from _asset_files(
                    menu, (icon.icon for icon in bot.icons if isinstance(icon, types.AttachMenuBotIcon))
                )
    elif method in {"bots.getPreviewMedias", "bots.getPreviewInfo", "bots.addPreviewMedia", "bots.editPreviewMedia"}:
        bot_peer = _original_peer(request.bot, expected)
        if bot_peer is None:
            return
        if method == "bots.getPreviewMedias" and isinstance(result, (tuple, list)):
            previews, preview_source = result, _PeerSource("preview", bot_peer)
        elif (
            name in {"bots.previewInfo", "botPreviewMedia"}
            and method != "bots.getPreviewMedias"
            and len(request.lang_code) <= 64
        ):
            previews = result.media if name == "bots.previewInfo" else (result,)
            preview_source = _PeerSource("previewInfo", bot_peer, language=request.lang_code)
        else:
            return
        for preview in previews:
            if isinstance(preview, types.BotPreviewMedia):
                yield from _media_assets(preview_source, preview.media)
    elif name == "users.savedMusic" and method in {"users.getSavedMusic", "users.getSavedMusicByID"}:
        user = _original_peer(request.id, expected)
        if user is not None:
            yield from _asset_files(_PeerSource("music", user), result.documents)
    elif name in {"stories.albums", "storyAlbum"} and method in {
        "stories.getAlbums",
        "stories.createAlbum",
        "stories.updateAlbum",
    }:
        owner = _original_peer(request.peer, expected)
        if owner is None:
            return
        for album in result.albums if name == "stories.albums" else (result,):
            if isinstance(album, types.StoryAlbum):
                yield from _asset_files(
                    _PeerSource("album", owner, album.album_id), (album.icon_photo, album.icon_video)
                )
    elif name == "ephemeral.welcomeMessages" and method == "ephemeral.getWelcomeMessages":
        owner = _original_peer(request.peer, expected)
        if owner is None:
            return
        for message in result.messages:
            if not isinstance(message, types.EphemeralMessage) or not message.welcome_template:
                continue
            if message.peer_id is not None and owner.kind != "self" and _peer(message.peer_id) != owner:
                continue
            origin = _PeerSource("welcome", owner, message.id)
            protected = message.noforwards or bool(getattr(message.media, "ttl_seconds", None))
            yield from _media_assets(origin, message.media, protected)
            reply = message.reply_to
            if (
                isinstance(reply, types.MessageReplyHeader)
                and not reply.reply_to_ephemeral
                and (reply.reply_to_peer_id is None or _peer(reply.reply_to_peer_id) == owner)
            ):
                yield from _media_assets(origin, reply.reply_media, protected)
            if isinstance(message.rich_message, types.RichMessage):
                yield from _asset_files(origin, message.rich_message.photos, protected)
                yield from _asset_files(origin, message.rich_message.documents, protected)
