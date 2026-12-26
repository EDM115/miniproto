"""Parse lightweight message markup and normalize Telegram message responses."""

from __future__ import annotations

import secrets
from collections.abc import Iterable
from dataclasses import dataclass
from typing import Literal

from miniproto.media.download import media_from_raw
from miniproto.raw import types
from miniproto.types import Message, Peer
from miniproto.updates.state import coerce_update_datetime, utc_now

MessageParseMode = Literal["markdown", "markdown-lite", "md", "plain", "text", "none"]


@dataclass(frozen=True, slots=True)
class ParsedMessageText:
    """Rendered message text and UTF-16-indexed MTProto entities.

    Attributes:
        text: Rendered text after supported delimiters and escapes are removed.
        entities: Immutable entities whose offsets and lengths are UTF-16 code units.
    """

    text: str
    entities: tuple[object, ...] = ()


def parse_message_text(text: str, parse_mode: str | None = None) -> ParsedMessageText:
    """Render the supported lightweight Markdown delimiters into MTProto entities.

    Args:
        text: Source message text. In Markdown mode, a backslash outside a delimited span escapes the next character.
        parse_mode: ``markdown``, ``markdown-lite`` or ``md`` parses ``**bold**``, ``__italic__``, inline backticks and triple-backtick blocks without nesting or language tags. ``None``, an empty spelling, ``plain``, ``text`` and ``none`` preserve text verbatim.

    Returns:
        Rendered text and entities whose offsets and lengths use UTF-16 code units. Trailing whitespace remains in the text but is excluded from each entity's length.

    Raises:
        ValueError: If ``parse_mode`` is not a supported spelling.
    """
    mode = _normalize_parse_mode(parse_mode)
    if mode is None:
        return ParsedMessageText(text=text)
    output: list[str] = []
    entities: list[object] = []
    index = 0
    offset = 0
    measured_fragments = 0
    while index < len(text):
        if text[index] == "\\" and index + 1 < len(text):
            output.append(text[index + 1])
            index += 2
            continue
        if text.startswith("***", index) and not text.startswith("****", index):
            # Markdown-lite has no nested bold/italic delimiter
            output.append("***")
            index += 3
            continue
        parsed = _parse_delimited_entity(text, index, output, offset, measured_fragments)
        if parsed is not None:
            next_index, offset, entity = parsed
            measured_fragments = len(output)
            if entity is not None:
                entities.append(entity)
            index = next_index
            continue
        literal = "```" if text.startswith("```", index) else text[index]
        output.append(literal)
        index += len(literal)
    return ParsedMessageText(text="".join(output), entities=tuple(entities))


def make_random_id() -> int:
    """Return a non-zero random 63-bit client message identifier."""
    return secrets.randbits(63) or 1


def message_from_send_result(
    result: object,
    *,
    peer: Peer,
    text: str,
    entities: Iterable[object] = (),
    random_id: int | None = None,
    schedule_date: int | None = None,
    quick_reply_shortcut: object | None = None,
) -> Message:
    """Normalize a send response, retaining supplied values when Telegram omits a message.

    Args:
        result: Raw send result or update container.
        peer: Destination peer used as the fallback message peer.
        text: Submitted text used if no raw message is present.
        entities: Submitted entities used if Telegram omits entities and the text is unchanged.
        random_id: Request identifier used to correlate the server-assigned message ID.
        schedule_date: Requested schedule date, used to identify messages in the peer's separate schedule queue.
        quick_reply_shortcut: Requested shortcut, used to identify messages in the quick reply sequence.

    Returns:
        The matching concrete message or the submitted text with the ID assigned by Telegram. If the response omits both message and ID, the fallback uses ID ``0`` and the current UTC time.
    """
    parsed_entities = tuple(entities)
    if isinstance(result, types.UpdateShortSentMessage):
        return Message(
            id=result.id,
            peer=peer,
            text=text,
            date=coerce_update_datetime(result.date),
            media=media_from_raw(result) if result.media is not None else None,
            entities=parsed_entities if result.entities is None else tuple(result.entities),
            raw=result,
        )
    if (
        isinstance(result, types.UpdateShortMessage | types.UpdateShortChatMessage)
        and result.out
        and quick_reply_shortcut is None
    ):
        matches = (
            peer.kind in {"user", "self"} and result.user_id == peer.id
            if isinstance(result, types.UpdateShortMessage)
            else peer.kind == "chat" and result.chat_id == peer.id
        )
        if matches:
            return Message(
                id=result.id,
                peer=peer,
                text=result.message,
                date=coerce_update_datetime(result.date),
                entities=_response_entities(result, text, parsed_entities),
                raw=result,
            )
    updates = _result_updates(result)
    assigned = {update.random_id: update.id for update in updates if isinstance(update, types.UpdateMessageID)}
    assigned_id = assigned.get(random_id) if random_id is not None else None
    if random_id is None and len(assigned) == 1:
        assigned_id = next(iter(assigned.values()))
    if not assigned or assigned_id is not None:
        if quick_reply_shortcut is not None:
            shortcut_id = (
                quick_reply_shortcut.shortcut_id
                if isinstance(quick_reply_shortcut, types.InputQuickReplyShortcutId)
                else None
            )
            raw_message = _find_message_result(
                updates, message_id=assigned_id, peer=peer, kind="shortcut", shortcut_id=shortcut_id
            )
        else:
            raw_message = None
            if schedule_date is not None:
                raw_message = _find_message_result(updates, message_id=assigned_id, peer=peer, kind="scheduled")
            # Telegram may send immediately when the date is close or the recipient is already online
            if raw_message is None:
                raw_message = _find_message_result(updates, message_id=assigned_id, peer=peer, kind="new")
        if raw_message is not None:
            return _message_from_raw(
                raw_message, fallback_peer=peer, fallback_text=text, fallback_entities=parsed_entities
            )
    return Message(id=assigned_id or 0, peer=peer, text=text, date=utc_now(), entities=parsed_entities, raw=result)


def message_from_raw(raw: types.Message, *, fallback_peer: Peer) -> Message:
    """Convert a raw Telegram message using ``fallback_peer`` for unknown peer forms.

    Args:
        raw: Concrete Telegram message object.
        fallback_peer: Destination peer retained when raw peer form is unknown or richer.
    """
    return _message_from_raw(raw, fallback_peer=fallback_peer)


def message_from_update_result(
    result: object,
    *,
    fallback_peer: Peer,
    fallback_text: str,
    entities: Iterable[object] = (),
    message_id: int | None = None,
    schedule_date: int | None = None,
    quick_reply_shortcut_id: int | None = None,
) -> Message:
    """Normalize an update response or create a fallback message when none is present.

    The fallback uses the supplied message ID (or ``0``) and current UTC time, preserving submitted text
    and entities for response forms that do not carry a message object.

    Args:
        result: Raw update or response container to inspect.
        fallback_peer: Peer used when no concrete message is found.
        fallback_text: Submitted text used by the synthetic fallback.
        entities: Submitted entities used if Telegram omits entities and the text is unchanged.
        message_id: Expected ID for an edited message.
        schedule_date: Requested date for edits to a scheduled message.
        quick_reply_shortcut_id: ID of the shortcut containing the message being edited.
    """
    parsed_entities = tuple(entities)
    if quick_reply_shortcut_id is not None:
        kind = "shortcut"
    elif schedule_date is not None:
        kind = "scheduled"
    elif message_id is not None:
        kind = "edit"
    else:
        kind = "any"
    raw_message = _find_message_result(
        _result_updates(result),
        message_id=message_id,
        peer=fallback_peer,
        kind=kind,
        shortcut_id=quick_reply_shortcut_id,
    )
    if raw_message is None:
        return Message(
            id=message_id or 0,
            peer=fallback_peer,
            text=fallback_text,
            date=utc_now(),
            entities=parsed_entities,
            raw=result,
        )
    return _message_from_raw(
        raw_message, fallback_peer=fallback_peer, fallback_text=fallback_text, fallback_entities=parsed_entities
    )


def messages_from_history_result(result: object, *, fallback_peer: Peer) -> tuple[Message, ...]:
    """Convert only concrete raw messages from a history result in source order.

    Args:
        result: Raw history response with an optional ``messages`` sequence.
        fallback_peer: Peer used for unknown raw peer representations.
    """
    raw_messages = getattr(result, "messages", ()) or ()
    return tuple(
        _message_from_raw(raw, fallback_peer=fallback_peer) for raw in raw_messages if isinstance(raw, types.Message)
    )


def _parse_delimited_entity(text: str, index: int, output: list[str], offset: int, measured_fragments: int) -> tuple[int, int, object | None] | None:  # fmt: skip
    """Parse one closed delimiter at ``index`` and append its rendered content.

    Args:
        text: Original unrendered message text.
        index: Character offset where a delimiter may begin.
        output: Rendered text fragments emitted before and including this entity.
        offset: UTF-16 length of the already measured output fragments.
        measured_fragments: Number of output fragments already included in ``offset``.
    """
    for delimiter, kind in (("```", "pre"), ("**", "bold"), ("__", "italic"), ("`", "code")):
        if not text.startswith(delimiter, index):
            continue
        content_start = index + len(delimiter)
        content_end = text.find(delimiter, content_start)
        if content_end < 0:
            return None
        content = text[content_start:content_end]
        offset += _utf16_length("".join(output[measured_fragments:]))
        output.append(content)
        trimmed = content.rstrip()
        length = _utf16_length(trimmed)
        entity = _entity(kind, offset, length) if length > 0 else None
        # Whitespace occupies one UTF-16 unit per character and still precedes the next entity
        return content_end + len(delimiter), offset + length + len(content) - len(trimmed), entity
    return None


def _entity(kind: str, offset: int, length: int) -> object:
    """Create the MTProto entity for a supported lightweight markup kind.

    Args:
        kind: Supported delimiter kind: bold, italic, code or pre.
        offset: UTF-16 start offset in the rendered text.
        length: UTF-16 entity length.
    """
    if kind == "bold":
        return types.MessageEntityBold(offset=offset, length=length)
    if kind == "italic":
        return types.MessageEntityItalic(offset=offset, length=length)
    if kind == "code":
        return types.MessageEntityCode(offset=offset, length=length)
    return types.MessageEntityPre(offset=offset, length=length, language="")


def _normalize_parse_mode(parse_mode: str | None) -> str | None:
    """Map public parse-mode aliases to parser modes or plain-text ``None``.

    Args:
        parse_mode: Optional public mode spelling supplied by the caller.
    """
    if parse_mode is None:
        return None
    normalized = parse_mode.strip().casefold().replace("_", "-")
    if normalized in {"", "none", "plain", "text"}:
        return None
    if normalized in {"markdown", "markdown-lite", "md"}:
        return normalized
    raise ValueError(f"unsupported parse mode: {parse_mode}")


def _result_updates(result: object) -> tuple[object, ...]:
    """Unwrap both single and batched updates before locating assignments and messages.

    Args:
        result: Decoded Telegram reply or update envelope.
    """
    if isinstance(result, types.UpdateShort):
        return (result.update,)
    if isinstance(result, types.Updates | types.UpdatesCombined):
        return result.updates
    return (result,)


def _find_message_result(
    updates: tuple[object, ...],
    *,
    message_id: int | None,
    peer: Peer,
    kind: Literal["new", "edit", "scheduled", "shortcut", "any"],
    shortcut_id: int | None = None,
) -> types.Message | None:
    """Match the peer, message ID and independent Telegram message sequence.

    Args:
        updates: Unwrapped response updates or a single raw message.
        message_id: Required message ID when supplied.
        peer: Destination peer used to disambiguate message boxes.
        kind: Expected operation, or any message when no operation was specified.
        shortcut_id: Expected quick reply shortcut ID when already known.
    """
    matched: types.Message | None = None
    ambiguous = False
    for update in updates:
        if isinstance(update, types.Message):
            raw = update
        elif (
            (kind in {"new", "any"} and isinstance(update, types.UpdateNewMessage | types.UpdateNewChannelMessage))
            or (
                kind in {"edit", "any"} and isinstance(update, types.UpdateEditMessage | types.UpdateEditChannelMessage)
            )
            or (kind in {"shortcut", "any"} and isinstance(update, types.UpdateQuickReplyMessage))
        ):
            raw = update.message
        elif isinstance(update, types.UpdateNewScheduledMessage):
            raw = update.message
            # Telegram may queue an unscheduled video while preparing other resolutions
            if kind not in {"scheduled", "any"} and not (
                kind == "new" and isinstance(raw, types.Message) and raw.video_processing_pending
            ):
                continue
        else:
            continue
        if not isinstance(raw, types.Message) or (message_id is not None and raw.id != message_id):
            continue
        if (shortcut_id is not None and raw.quick_reply_shortcut_id != shortcut_id) or _peer_from_raw(
            raw.peer_id, peer
        ) != peer:
            continue
        if message_id is not None or kind == "any":
            return raw
        # Without an assignment, prefer the unique outgoing message to unrelated incoming updates
        if matched is None or (raw.out and not matched.out):
            matched = raw
            ambiguous = False
        elif raw.out == matched.out and raw.id != matched.id:
            ambiguous = True
    return None if ambiguous else matched


def _response_entities(
    raw: types.Message | types.UpdateShortMessage | types.UpdateShortChatMessage,
    fallback_text: str | None,
    fallback_entities: tuple[object, ...],
) -> tuple[object, ...]:
    """Use submitted spans only for the same text and only if the server omitted the vector.

    Args:
        raw: Raw message whose entities and returned text are inspected.
        fallback_text: Submitted text for comparison when the response omits formatting.
        fallback_entities: Submitted entities usable only when the text still matches.
    """
    if raw.entities is not None:
        return tuple(raw.entities)
    return fallback_entities if raw.message == fallback_text else ()


def _message_from_raw(
    raw: types.Message,
    *,
    fallback_peer: Peer,
    fallback_text: str | None = None,
    fallback_entities: tuple[object, ...] = (),
) -> Message:
    """Build a message model with normalized media and fallback peer/entity data.

    Args:
        raw: Concrete Telegram message object.
        fallback_peer: Peer used when raw peer conversion cannot identify a kind.
        fallback_text: Submitted text used to check whether the fallback entities still apply.
        fallback_entities: Submitted entities used only when raw entities are absent.
    """
    return Message(
        id=raw.id,
        peer=_peer_from_raw(raw.peer_id, fallback_peer),
        text=raw.message,
        date=coerce_update_datetime(raw.date),
        media=media_from_raw(raw) if raw.media is not None else None,
        entities=_response_entities(raw, fallback_text, fallback_entities),
        raw=raw,
    )


def _peer_from_raw(raw_peer: object, fallback: Peer) -> Peer:
    """Convert supported raw peer IDs, retaining richer matching fallback metadata.

    Args:
        raw_peer: Raw Telegram peer identifier to convert.
        fallback: Submitted peer retained for matching IDs or unsupported forms.
    """
    if isinstance(raw_peer, types.PeerUser):
        if fallback.kind in {"self", "user"} and fallback.id == raw_peer.user_id:
            return fallback
        return Peer(id=raw_peer.user_id, kind="user")
    if isinstance(raw_peer, types.PeerChat):
        if fallback.kind == "chat" and fallback.id == raw_peer.chat_id:
            return fallback
        return Peer(id=raw_peer.chat_id, kind="chat")
    if isinstance(raw_peer, types.PeerChannel):
        if fallback.kind == "channel" and fallback.id == raw_peer.channel_id:
            return fallback
        return Peer(id=raw_peer.channel_id, kind="channel")
    return fallback


def _utf16_length(value: str) -> int:
    """Return a string length in Telegram entity UTF-16 code units.

    Args:
        value: Text whose code-unit length is required.
    """
    return len(value) if value.isascii() else len(value.encode("utf-16-le")) // 2


__all__ = [
    "MessageParseMode",
    "ParsedMessageText",
    "make_random_id",
    "message_from_raw",
    "message_from_send_result",
    "message_from_update_result",
    "messages_from_history_result",
    "parse_message_text",
]
