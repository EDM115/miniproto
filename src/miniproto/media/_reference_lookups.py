"""One-use Telegram read requests for file origins that must stay out of automatic renewal."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from typing import TYPE_CHECKING

from miniproto.file_id import MAX_FILE_REFERENCE_LENGTH, _is_protected_media
from miniproto.media._reference_sources import _media_files, _peer, _webpage_files
from miniproto.media.download import MediaDownloadError
from miniproto.peers import input_peer_from_peer
from miniproto.raw import functions, types
from miniproto.types import Peer

if TYPE_CHECKING:
    from miniproto.media.references import FileReferenceCache, FileReferenceSource, _File, _Key, _Resolve

# Local retention limits for a single explicitly requested lookup
_MAX_FILES = 1024
_MAX_URL_BYTES = 8192
_MAX_TRANSACTION_BYTES = 512


def _valid_long(value: int, *, positive: bool = False) -> bool:
    """Validate a retained TL long before keeping it as a locator.

    Args:
        value: Raw constructor field supplied by the caller.
        positive: Whether this field identifies a file, peer or event.
    """
    return type(value) is int and (1 if positive else -(1 << 63)) <= value < 1 << 63


def _file_key(file: _File | types.InputDocumentFileLocation | types.InputPhotoFileLocation) -> _Key:
    """Validate a caller-supplied document or photo identity before a sensitive lookup.

    Args:
        file: Selected attachment or rejected file location.
    """
    if not _valid_long(file.id, positive=True) or not _valid_long(file.access_hash):
        raise ValueError("invalid file identity for reference lookup")
    if not isinstance(file.file_reference, bytes) or len(file.file_reference) > MAX_FILE_REFERENCE_LENGTH:
        raise ValueError("invalid file reference for lookup")
    return isinstance(file, (types.Photo, types.InputPhotoFileLocation)), file.id, file.access_hash


def _bounded_text(value: str, limit: int) -> bool:
    """Bound the locator before encoding and reject blank or invalid text.

    Args:
        value: Caller-supplied Telegram locator.
        limit: Local maximum length in UTF-8 bytes.
    """
    if type(value) is not str or not 0 < len(value) <= limit or not value.strip():
        return False
    try:
        return len(value.encode()) <= limit
    except UnicodeEncodeError:
        return False


def _keys(files: Iterable[_File]) -> frozenset[_Key]:
    """Retain only a small set of file identities from a page or already revealed message.

    Args:
        files: Direct attachments eligible for this read.
    """
    keys = set()
    for index, file in enumerate(files):
        if index >= _MAX_FILES:
            raise ValueError("too many files in the reference source")
        keys.add(_file_key(file))
    if not keys:
        raise ValueError("reference source has no eligible document or photo")
    return frozenset(keys)


def _paid_files(items: tuple[object, ...], *, wrapped: bool) -> Iterator[_File]:
    """Accept only a complete collection of revealed, ordinary photo or video attachments.

    Args:
        items: Extended media from a paid message, update or transaction.
        wrapped: Whether each entry must be a MessageExtendedMedia constructor.
    """
    if not items or len(items) > _MAX_FILES:
        return
    for item in items:
        if wrapped:
            if not isinstance(item, types.MessageExtendedMedia):
                return
            item = item.media
        if not isinstance(item, (types.MessageMediaPhoto, types.MessageMediaDocument)):
            return
        if _is_protected_media(item):
            raise MediaDownloadError("protected paid media cannot renew a file reference")
    for item in items:
        yield from _media_files(item.media if isinstance(item, types.MessageExtendedMedia) else item)


@dataclass(frozen=True, slots=True, repr=False)
class _ExplicitLookup:
    """Hold only the bounded locator and file identities needed for one Telegram getter.

    Attributes:
        request: Exact direct read, absent when a paid message still needs peer resolution.
        peer: Known owner whose protection state must be checked before and after the read.
        id: Original webpage or paid message ID.
        keys: File identities supplied by the initial webpage or revealed message.
    """

    request: (
        functions.MessagesGetWebPage | functions.ChannelsGetAdminLog | functions.PaymentsGetStarsTransactionsByID | None
    )
    peer: Peer | None = None
    id: int = 0
    keys: frozenset[_Key] | None = None

    async def getter(self, resolve: _Resolve) -> object:
        """Resolve only a paid message's original peer using the active login.

        Args:
            resolve: Current client's peer resolver.
        """
        if self.request is not None:
            return self.request
        if self.peer is None:
            raise ValueError("paid message has no peer")
        peer = await resolve(self.peer)
        if peer.id != self.peer.id or peer.kind != self.peer.kind:
            raise MediaDownloadError("paid message peer changed during reference refresh")
        return functions.MessagesGetExtendedMedia(peer=input_peer_from_peer(peer), id=(self.id,))

    def files(self, cache: FileReferenceCache, result: object) -> Iterator[_File]:
        """Match the selected source within the expected response without indexing that response.

        Args:
            cache: Active login's protection context and ordinary message traverser.
            result: Decoded response from this lookup.
        """
        if isinstance(self.request, functions.MessagesGetWebPage):
            if (
                isinstance(result, types.MessagesWebPage)
                and isinstance(result.webpage, types.WebPage)
                and result.webpage.id == self.id
                and result.webpage.url == self.request.url
            ):
                yield from _webpage_files(result.webpage)
        elif isinstance(self.request, functions.ChannelsGetAdminLog):
            if isinstance(result, types.ChannelsAdminLogResults) and len(result.events) == 1:
                event = result.events[0]
                if isinstance(event, types.ChannelAdminLogEvent) and event.id == self.request.max_id:
                    yield from _admin_files(cache, self.request.channel.channel_id, event.action)
        elif isinstance(self.request, functions.PaymentsGetStarsTransactionsByID):
            if not isinstance(result, types.PaymentsStarsStatus) or not result.history or len(result.history) != 1:
                return
            transaction = result.history[0]
            target = self.request.id[0]
            if (
                isinstance(transaction, types.StarsTransaction)
                and transaction.id == target.id
                and transaction.refund == target.refund
                and not transaction.pending
                and not transaction.failed
                and isinstance(transaction.peer, types.StarsTransactionPeer)
            ):
                cache._check_protection(_peer(transaction.peer.peer), result.chats)
                yield from _paid_files(transaction.extended_media or (), wrapped=False)
        else:
            if isinstance(result, (types.Updates, types.UpdatesCombined)):
                updates = result.updates
            elif isinstance(result, types.UpdateShort):
                updates = (result.update,)
            else:
                return
            for update in updates:
                if (
                    isinstance(update, types.UpdateMessageExtendedMedia)
                    and update.msg_id == self.id
                    and _peer(update.peer) == self.peer
                ):
                    yield from _paid_files(update.extended_media, wrapped=True)


def _admin_files(cache: FileReferenceCache, channel_id: int, action: object) -> Iterator[_File]:
    """Select direct media and messages belonging to the requested channel event.

    Args:
        cache: Current login's message and protection context.
        channel_id: Channel whose admin event was requested.
        action: Exact event's action constructor.
    """
    if isinstance(action, types.ChannelAdminLogEventActionChangePhoto):
        for photo in (action.prev_photo, action.new_photo):
            if isinstance(photo, types.Photo):
                yield photo
        return
    if isinstance(action, types.ChannelAdminLogEventActionChangeWallpaper):
        for wallpaper in (action.prev_value, action.new_value):
            if isinstance(wallpaper, types.WallPaper) and isinstance(wallpaper.document, types.Document):
                yield wallpaper.document
        return
    if isinstance(action, types.ChannelAdminLogEventActionEditMessage):
        messages = (action.prev_message, action.new_message)
    elif isinstance(
        action,
        (
            types.ChannelAdminLogEventActionUpdatePinned,
            types.ChannelAdminLogEventActionSendMessage,
            types.ChannelAdminLogEventActionDeleteMessage,
            types.ChannelAdminLogEventActionStopPoll,
        ),
    ):
        messages = (action.message,)
    else:
        return
    channel = types.PeerChannel(channel_id=channel_id)
    if any(
        isinstance(message, types.Message) and message.peer_id == channel and _is_protected_media(message)
        for message in messages
    ):
        raise MediaDownloadError("protected admin log media cannot renew a file reference")
    for message in messages:
        if not isinstance(message, (types.Message, types.MessageService)) or message.peer_id != channel:
            continue
        for file, _, protected in cache._message(message, False):
            if protected:
                raise MediaDownloadError("protected admin log media cannot renew a file reference")
            yield file


def _explicit_lookup(source: FileReferenceSource) -> _ExplicitLookup:
    """Validate a narrow getter or reduce a raw Telegram object to its lookup fields.

    Args:
        source: Caller-selected webpage, revealed paid message, admin event read or transaction read.
    """
    if isinstance(source, types.WebPage):
        if not _valid_long(source.id):
            raise ValueError("invalid webpage ID")
        if not _bounded_text(source.url, _MAX_URL_BYTES) or not source.url.lower().startswith(("http://", "https://")):
            raise ValueError("expected a bounded HTTP or HTTPS webpage URL")
        request = functions.MessagesGetWebPage(url=source.url, hash=0)
        return _ExplicitLookup(request, id=source.id, keys=_keys(_webpage_files(source)))
    if isinstance(source, types.Message):
        peer = _peer(source.peer_id)
        if (
            not isinstance(source.media, types.MessageMediaPaidMedia)
            or not isinstance(source.peer_id, (types.PeerChannel, types.PeerUser))
            or peer is None
            or not _valid_long(peer.id, positive=True)
            or type(source.id) is not int
            or not 0 < source.id < 1 << 31
            or source.quick_reply_shortcut_id is not None
        ):
            raise ValueError("expected a posted paid message with a user or channel peer")
        if source.noforwards or source.ttl_period:
            raise MediaDownloadError("protected paid messages cannot renew a file reference")
        return _ExplicitLookup(None, peer, source.id, _keys(_paid_files(source.media.extended_media, wrapped=True)))
    if isinstance(source, functions.ChannelsGetAdminLog):
        if (
            type(source.channel) is not types.InputChannel
            or not _valid_long(source.channel.channel_id, positive=True)
            or not _valid_long(source.channel.access_hash)
            or source.q != ""
            or source.limit != 1
            or source.min_id != source.max_id
            or not _valid_long(source.max_id, positive=True)
            or source.admins is not None
            or source.events_filter is not None
        ):
            raise ValueError("expected an unfiltered single admin event with equal positive min_id and max_id")
        channel = source.channel
        event = functions.ChannelsGetAdminLog(
            channel=channel, q="", max_id=source.max_id, min_id=source.max_id, limit=1
        )
        return _ExplicitLookup(event, Peer(id=channel.channel_id, kind="channel"))
    if isinstance(source, functions.PaymentsGetStarsTransactionsByID):
        peer = _peer(source.peer)
        if (
            type(source.peer) not in (types.InputPeerSelf, types.InputPeerUser, types.InputPeerChannel)
            or peer is None
            or (
                peer.kind != "self"
                and (not _valid_long(peer.id, positive=True) or not _valid_long(source.peer.access_hash))
            )
            or type(source.ton) is not bool
            or len(source.id) != 1
            or type(source.id[0]) is not types.InputStarsTransaction
            or type(source.id[0].refund) is not bool
            or not _bounded_text(source.id[0].id, _MAX_TRANSACTION_BYTES)
        ):
            raise ValueError("expected one bounded transaction ID and a direct account, user or channel peer")
        transaction = types.InputStarsTransaction(id=source.id[0].id, refund=source.id[0].refund)
        history = functions.PaymentsGetStarsTransactionsByID(peer=source.peer, id=(transaction,), ton=source.ton)
        return _ExplicitLookup(history, peer)
    raise TypeError("unsupported explicit file reference source")
