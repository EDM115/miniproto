from __future__ import annotations

import base64
import json

import pytest

from miniproto import Media, Peer, decode_file_id, encode_file_id, input_media_from_file_id, media_from_file_id
from miniproto.media import media_from_raw
from miniproto.messages import message_from_raw, message_from_send_result
from miniproto.raw import types


def test_file_id_round_trips_document_like_media() -> None:
    document = types.Document(
        id=100,
        access_hash=200,
        file_reference=b"ref",
        date=1_700_000_000,
        mime_type="video/mp4",
        size=1234,
        dc_id=4,
        attributes=(
            types.DocumentAttributeVideo(duration=1.5, w=320, h=240),
            types.DocumentAttributeFilename(file_name="clip.mp4"),
        ),
    )
    file_id = encode_file_id(document)
    decoded = decode_file_id(file_id)
    assert decoded.kind == "document"
    assert decoded.id == 100
    assert decoded.access_hash == 200
    assert decoded.file_reference == b"ref"
    assert decoded.dc_id == 4
    assert decoded.size == 1234
    assert decoded.file_name == "clip.mp4"
    assert decoded.mime_type == "video/mp4"
    media = media_from_file_id(file_id)
    assert media.file_id == file_id
    assert isinstance(media.location, types.InputDocumentFileLocation)
    input_media = input_media_from_file_id(file_id, spoiler=True)
    assert isinstance(input_media, types.InputMediaDocument)
    assert input_media.spoiler is True
    assert isinstance(input_media.id, types.InputDocument)
    assert input_media.id.id == 100


def test_file_id_round_trips_photo_media() -> None:
    photo = types.Photo(
        has_stickers=False,
        id=101,
        access_hash=201,
        file_reference=b"",
        date=1_700_000_000,
        sizes=(
            types.PhotoSize(type="m", w=100, h=100, size=333),
            types.PhotoSizeProgressive(type="x", w=1280, h=720, sizes=(400, 4567)),
        ),
        video_sizes=(),
        dc_id=2,
    )
    file_id = encode_file_id(photo)
    decoded = decode_file_id(file_id)
    assert decoded.kind == "photo"
    assert decoded.file_reference == b""
    assert decoded.thumb_size == "x"
    assert decoded.size == 4567
    media = media_from_file_id(file_id)
    assert media.mime_type == "image/jpeg"
    assert isinstance(media.location, types.InputPhotoFileLocation)
    input_media = input_media_from_file_id(file_id)
    assert isinstance(input_media, types.InputMediaPhoto)
    assert isinstance(input_media.id, types.InputPhoto)


@pytest.mark.parametrize("kind", ["document", "photo"])
@pytest.mark.parametrize("restriction", ["protected", "timed", "once", "disabled"])
def test_file_id_honors_retained_content_protection_and_self_destruction(kind: str, restriction: str) -> None:
    ttl = {"protected": None, "timed": 5, "once": 0x7FFFFFFF, "disabled": 0}[restriction]
    media: object
    if kind == "document":
        document = types.Document(
            id=42,
            access_hash=-71,
            file_reference=b"ref",
            date=1,
            mime_type="video/mp4",
            size=16,
            dc_id=2,
            attributes=(),
        )
        media = types.MessageMediaDocument(document=document, ttl_seconds=ttl)
    else:
        photo = types.Photo(
            id=42,
            access_hash=-71,
            file_reference=b"ref",
            date=1,
            sizes=(types.PhotoSize(type="x", w=480, h=320, size=17),),
            dc_id=2,
        )
        media = types.MessageMediaPhoto(photo=photo, ttl_seconds=ttl)
    raw = types.Message(
        id=7, peer_id=types.PeerUser(user_id=11), message="", date=1, media=media, noforwards=restriction == "protected"
    )
    normalized = message_from_raw(raw, fallback_peer=Peer(id=11, kind="user"))
    assert normalized is not None and normalized.media is not None
    if restriction == "disabled":
        assert normalized.media.file_id == encode_file_id(raw) == encode_file_id(normalized)
        assert decode_file_id(encode_file_id(raw)).kind == kind
    else:
        assert normalized.media.file_id is None
        for value in (raw, normalized, normalized.media):
            with pytest.raises(ValueError, match="protected"):
                encode_file_id(value)


@pytest.mark.parametrize("short", [True, False])
@pytest.mark.parametrize("period", [0, 3600])
def test_message_auto_delete_survives_normalization_and_blocks_portable_ids(short: bool, period: int) -> None:
    document = types.Document(
        id=42, access_hash=-71, file_reference=b"ref", date=1, mime_type="video/mp4", size=16, dc_id=2, attributes=()
    )
    attachment = types.MessageMediaDocument(document=document)
    peer = Peer(id=11, kind="user")
    if short:
        raw = types.UpdateShortSentMessage(id=7, pts=1, pts_count=1, date=1, media=attachment, ttl_period=period)
        message = message_from_send_result(raw, peer=peer, text="")
    else:
        raw = types.Message(
            id=7, peer_id=types.PeerUser(user_id=11), message="", date=1, media=attachment, ttl_period=period
        )
        message = message_from_raw(raw, fallback_peer=peer)
    media = media_from_raw(raw)
    assert media is not None and message.media is not None
    for source in (raw, media, message, message.media):
        if period:
            with pytest.raises(ValueError, match="protected"):
                encode_file_id(source)
        else:
            assert decode_file_id(encode_file_id(source)).id == document.id


def test_file_id_rejects_conversation_protection_without_a_raw_media_flag() -> None:
    location = types.InputDocumentFileLocation(id=42, access_hash=-71, file_reference=b"ref", thumb_size="")
    protected = Media(id=42, location=location, protected=True)
    assert protected.file_id is None
    with pytest.raises(ValueError, match="protected"):
        encode_file_id(protected)


def test_file_id_rejects_protected_story_and_embedded_only_photo_previews() -> None:
    photo = types.Photo(
        id=42,
        access_hash=-71,
        file_reference=b"ref",
        date=1,
        dc_id=2,
        sizes=(
            types.PhotoStrippedSize(type="i", bytes=b"preview"),
            types.PhotoPathSize(type="j", bytes=b"outline"),
            types.PhotoSizeEmpty(type="s"),
        ),
    )
    normalized = media_from_raw(photo)
    assert normalized is not None and normalized.location is None and normalized.file_id is None
    with pytest.raises(ValueError, match="downloadable"):
        encode_file_id(photo)
    full = types.Photo(
        id=42,
        access_hash=-71,
        file_reference=b"ref",
        date=1,
        dc_id=2,
        sizes=(*photo.sizes, types.PhotoSize(type="x", w=200, h=160, size=54)),
    )
    story = types.StoryItem(id=7, date=1, expire_date=10, media=types.MessageMediaPhoto(photo=full), noforwards=True)
    with pytest.raises(ValueError, match="protected"):
        encode_file_id(story)
    unprotected = types.StoryItem(id=7, date=1, expire_date=10, media=story.media)
    assert decode_file_id(encode_file_id(unprotected)).thumb_size == "x"


def test_file_id_video_cover_requires_non_destructing_media() -> None:
    location = types.InputDocumentFileLocation(id=42, access_hash=-98278, file_reference=b"private-ref", thumb_size="")
    file_id = encode_file_id(location)
    cover = types.InputPhoto(id=2, access_hash=3, file_reference=b"cover")
    with pytest.raises(ValueError, match="video_cover"):
        input_media_from_file_id(file_id, video_cover=cover, ttl_seconds=4)
    result = input_media_from_file_id(file_id, video_cover=cover, video_timestamp=7, ttl_seconds=0)
    assert isinstance(result, types.InputMediaDocument)
    assert result.video_cover == cover and result.video_timestamp == 7
    assert "private-ref" not in repr(decode_file_id(file_id))
    assert "-98278" not in repr(decode_file_id(file_id))


def test_file_id_rejects_excessively_nested_json_as_a_validation_error() -> None:
    encoded = base64.urlsafe_b64encode(b"[" * 8192 + b"]" * 8192).decode().rstrip("=")
    with pytest.raises(ValueError):
        decode_file_id(f"mpf1_{encoded}")


@pytest.mark.parametrize("file_id", ("mpf1_%%%", "mpf1_" + "A" * (64 * 1024 + 1)), ids=("invalid-base64", "oversized"))
def test_file_id_rejects_invalid_or_oversized_base64_payload(file_id: str) -> None:
    with pytest.raises(ValueError):
        decode_file_id(file_id)


def test_file_id_rejects_out_of_range_integer_fields() -> None:
    payload = {"k": "d", "id": 1 << 80, "ah": 2, "fr": "cmVm"}
    encoded = base64.urlsafe_b64encode(json.dumps(payload).encode()).decode().rstrip("=")

    with pytest.raises(ValueError, match="id"):
        decode_file_id(f"mpf1_{encoded}")


@pytest.mark.parametrize("key", ["id", "ah", "dc", "s"])
@pytest.mark.parametrize("value", [True, False])
def test_file_id_requires_integer_fields(key: str, value: bool) -> None:
    payload = {"k": "d", "id": 1, "ah": 2, "fr": "", key: value}
    encoded = base64.urlsafe_b64encode(json.dumps(payload).encode()).decode().rstrip("=")
    with pytest.raises(ValueError, match=key):
        decode_file_id(f"mpf1_{encoded}")
