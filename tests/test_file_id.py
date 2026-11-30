from __future__ import annotations

import base64
import json

import pytest

from miniproto import decode_file_id, encode_file_id, input_media_from_file_id, media_from_file_id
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
