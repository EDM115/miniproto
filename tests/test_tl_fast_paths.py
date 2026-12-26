from __future__ import annotations

import re
import struct
from collections.abc import Callable
from typing import Any, cast

import pytest

from miniproto import _native_fallback
from miniproto.crypto import native
from miniproto.mtproto.codec import (
    BadMsgNotification,
    BadServerSalt,
    GzipPacked,
    MessageContainer,
    MessageContainerItem,
    MsgResendReq,
    MsgsAck,
    MsgsStateInfo,
    MsgsStateReq,
    Pong,
    RpcResult,
    decode_message_body,
    encode_message_body,
)
from miniproto.raw import functions, types
from miniproto.raw.base import TLObject
from miniproto.tl import fast
from miniproto.tl.codec import TLCodecError, decode_vector, encode_bytes, encode_vector
from miniproto.tl.fast_metadata import FAST_PATHS, FAST_PATHS_BY_ID, SCHEMA_JSON_SHA256, SCHEMA_LAYER

_API_PATHS = tuple(entry for entry in FAST_PATHS if entry["source"] == "api")
_SERVICE_PATHS = tuple(entry for entry in FAST_PATHS if entry["source"] == "mtproto")
_SERVICE_IDS = {entry["name"]: cast(int, entry["constructor_id"]) for entry in _SERVICE_PATHS}
_INT_VALUES = (0, -1, 2**31 - 1, -(2**31), 123456)
_LONG_VALUES = (0, -1, 2**63 - 1, -(2**63), 1 << 40)
_BYTE_LENGTHS = (0, 1, 253, 254, 300)


def _has_direction(entry: dict[str, Any], direction: str) -> bool:
    return direction in cast(list[str], entry["directions"])


def test_fast_path_metadata_is_internally_consistent() -> None:
    assert SCHEMA_LAYER > 0
    assert re.fullmatch(r"[0-9a-f]{64}", SCHEMA_JSON_SHA256)
    assert FAST_PATHS
    assert len(FAST_PATHS_BY_ID) == len(FAST_PATHS)
    assert len(_API_PATHS) + len(_SERVICE_PATHS) == len(FAST_PATHS)
    assert set(FAST_PATHS_BY_ID) == {cast(int, entry["constructor_id"]) for entry in FAST_PATHS}


@pytest.mark.parametrize("entry", _API_PATHS, ids=lambda entry: cast(str, entry["name"]))
@pytest.mark.parametrize("variant", range(5))
def test_every_selected_api_constructor_matches_generated_python_oracle(
    entry: dict[str, Any], variant: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    if not fast.native_fast_paths_available():
        pytest.skip("native TL fast paths are unavailable")
    obj = cast(Any, _api_object(entry, variant))
    native_boxed = obj._serialize(boxed=True)
    native_bare = obj._serialize(boxed=False)
    with monkeypatch.context() as fallback:
        fallback.setattr(fast, "_native_encode", None)
        python_boxed = obj._serialize(boxed=True)
        python_bare = obj._serialize(boxed=False)
    assert native_boxed == python_boxed
    assert native_bare == python_bare

    if not _has_direction(entry, "decode"):
        return
    prefix = b"prep"
    suffix = b"tail"
    cls = cast(Any, type(obj))
    complete = cls.deserialize(native_boxed)
    native_obj, native_offset = cls._deserialize(prefix + native_boxed + suffix, len(prefix), boxed=True)
    native_fields = cls._deserialize(prefix + native_bare + suffix, len(prefix), boxed=False)
    with monkeypatch.context() as fallback:
        fallback.setattr(fast, "_native_decode", None)
        python_complete = cls.deserialize(python_boxed)
        python_obj, python_offset = cls._deserialize(prefix + python_boxed + suffix, len(prefix), boxed=True)
        python_fields = cls._deserialize(prefix + python_bare + suffix, len(prefix), boxed=False)
    assert complete == python_complete == native_obj == python_obj == obj
    assert type(complete) is cls and complete is not native_obj and complete is not obj
    assert native_offset == python_offset == len(prefix) + len(native_boxed)
    assert native_fields == python_fields == (obj, len(prefix) + len(native_bare))


@pytest.mark.parametrize("entry", _SERVICE_PATHS, ids=lambda entry: cast(str, entry["name"]))
@pytest.mark.parametrize("variant", range(5))
def test_every_selected_service_constructor_matches_python_oracle(
    entry: dict[str, Any], variant: int, monkeypatch: pytest.MonkeyPatch
) -> None:
    if not fast.native_fast_paths_available():
        pytest.skip("native TL fast paths are unavailable")
    body = _service_object(cast(str, entry["name"]), variant)
    native_encoded = encode_message_body(body)
    with monkeypatch.context() as fallback:
        fallback.setattr(fast, "_native_encode", None)
        python_encoded = encode_message_body(body)
    assert native_encoded == python_encoded

    native_decoded = decode_message_body(native_encoded)
    with monkeypatch.context() as fallback:
        fallback.setattr(fast, "_native_decode", None)
        python_decoded = decode_message_body(python_encoded)
    assert native_decoded == python_decoded


@pytest.mark.parametrize(
    "entry",
    tuple(entry for entry in _API_PATHS if _has_direction(entry, "decode")),
    ids=lambda entry: cast(str, entry["name"]),
)
def test_selected_api_decoders_preserve_mismatch_and_malformed_failures(entry: dict[str, Any]) -> None:
    if not fast.native_fast_paths_available():
        pytest.skip("native TL fast paths are unavailable")
    obj = cast(Any, _api_object(entry, 4))
    cls = cast(Any, type(obj))
    encoded = obj.serialize()
    with pytest.raises(TLCodecError, match="expected constructor"):
        cls._deserialize(b"\x00\x00\x00\x00")
    with pytest.raises(TLCodecError, match="expected constructor"):
        cls.deserialize(b"\x00\x00\x00\x00")
    with pytest.raises(TLCodecError, match="trailing bytes"):
        cls.deserialize(encoded + b"extra")
    for truncated in (b"", encoded[:1], encoded[:-1]):
        with pytest.raises(ValueError):
            cls._deserialize(truncated)
        with pytest.raises(ValueError):
            cls.deserialize(truncated)


def test_generated_record_dispatch_preserves_custom_decoders_and_mutable_snapshots(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Keep tuple hooks effective for complete and embedded records while mutable buffers follow Python decoding."""
    cls: Any = types.FileHash
    original = cls(offset=3, limit=7, hash=b"original")
    substituted = cls(offset=5, limit=11, hash=b"override")
    wire = original.serialize()

    def decode(constructor_id: int, data: bytes, offset: int, boxed: bool) -> tuple[tuple[object, ...], int]:
        """Return different fields to distinguish this decoder from the default implementation."""
        assert constructor_id == cls.CONSTRUCTOR_ID
        expected = wire if boxed else wire[4:]
        assert type(data) is bytes and data[offset:].startswith(expected)
        return (substituted.offset, substituted.limit, substituted.hash), offset + len(expected)

    monkeypatch.setattr(fast, "_native_decode", decode)
    assert cls.deserialize(wire) == substituted
    assert cls._deserialize(b"prefix" + wire[4:] + b"tail", 6, boxed=False) == (substituted, len(wire) + 2)
    source = bytearray(wire)
    results = (cls.deserialize(source), cls.deserialize(memoryview(source)))
    source[:] = bytes(len(source))
    assert results == (original, original)
    assert all(type(result.hash) is bytes for result in results)


def test_generated_record_subclass_can_override_prefix_decoding() -> None:
    """Preserve the public complete decoder's delegation to a subclass prefix reader."""

    class CustomHash(types.FileHash):
        @classmethod
        def _deserialize(
            cls, data: bytes | memoryview, offset: int = 0, *, boxed: bool = True
        ) -> tuple[CustomHash, int]:
            """Read a custom prefix before the ordinary boxed or bare record."""
            if data[offset : offset + 2] != b"ok":
                raise ValueError("invalid custom prefix")
            return cast(Any, super())._deserialize(data, offset + 2, boxed=boxed)

    value = CustomHash(offset=11, limit=18, hash=b"hash")
    wire = b"ok" + value.serialize()
    result = CustomHash.deserialize(wire)
    assert type(result) is CustomHash and result == value
    with pytest.raises(TLCodecError, match="trailing bytes"):
        CustomHash.deserialize(wire + b"tail")


def test_native_record_binding_requires_compatible_fields_and_valid_offsets() -> None:
    """Decode a standalone and embedded value, declining layouts that need Python token conversion."""
    native_record = pytest.importorskip("miniproto._native").tl_fast_decode_record
    cls: Any = types.FileHash
    value = cls(offset=3, limit=7, hash=b"original")
    wire = value.serialize()
    slots = cls._tl_slots
    complete = native_record(cls.CONSTRUCTOR_ID, wire, slots, object.__new__)
    embedded, end = native_record(
        cls.CONSTRUCTOR_ID, b"pre" + wire[4:] + b"suffix", slots, object.__new__, 3, False, False
    )
    assert complete == embedded == value
    assert complete is not embedded and end == len(wire) - 1
    assert native_record(cls.CONSTRUCTOR_ID, wire, (cls, ()), object.__new__) is None
    upload: Any = types.UploadFile
    assert native_record(upload.CONSTRUCTOR_ID, b"", upload._tl_slots, object.__new__) is None
    for offset in (-1, len(wire) + 1):
        with pytest.raises(ValueError):
            native_record(cls.CONSTRUCTOR_ID, wire, slots, object.__new__, offset, True, False)
    with pytest.raises(TypeError):
        cls._deserialize(wire, None)


@pytest.mark.parametrize("entry", _SERVICE_PATHS, ids=lambda entry: cast(str, entry["name"]))
def test_selected_service_decoders_reject_malformed_input(entry: dict[str, Any]) -> None:
    if not fast.native_fast_paths_available():
        pytest.skip("native TL fast paths are unavailable")
    body = _service_object(cast(str, entry["name"]), 4)
    encoded = encode_message_body(body)
    with pytest.raises(ValueError):
        fast.decode_fast(cast(int, entry["constructor_id"]), b"\x00\x00\x00\x00")
    with pytest.raises(ValueError):
        fast.decode_fast(cast(int, entry["constructor_id"]), encoded[:3])


def test_unknown_constructor_and_incomplete_native_capability_use_fallback(monkeypatch: pytest.MonkeyPatch) -> None:
    if fast.native_fast_paths_available():
        assert fast.encode_fast(0xDEADBEEF, (), boxed=True) is None
        assert fast.decode_fast(0xDEADBEEF, b"", 0, boxed=False) is None
    obj = functions.UploadSaveFilePart(file_id=1, file_part=2, bytes=b"part")
    expected = obj.serialize()
    monkeypatch.setattr(fast, "_native_encode", None)
    monkeypatch.setattr(fast, "_native_decode", None)
    assert obj.serialize() == expected
    assert type(obj).deserialize(expected) == obj


def test_mtproto_service_decoder_leaves_selected_api_results_for_generic_dispatch() -> None:
    value = types.UploadFile(type=types.StorageFileUnknown(), mtime=1_700_000_000, bytes=b"payload")
    encoded = value.serialize()

    assert bytes(cast(bytes | memoryview, decode_message_body(encoded))) == encoded


def _api_object(entry: dict[str, Any], variant: int) -> TLObject:
    namespace = functions if entry["kind"] == "function" else types
    cls = cast(type[TLObject], getattr(namespace, cast(str, entry["python_type"])))
    kwargs = {field.python_name: _api_value(field.type, field.name, variant) for field in cls.TL_FIELDS}
    return cls(**kwargs)


def _api_value(type_name: str, field_name: str, variant: int) -> object:
    if type_name == "true":
        return bool(variant & (2 if field_name == "cdn_supported" else 1))
    if type_name in {"int", "long"}:
        values = _INT_VALUES if type_name == "int" else _LONG_VALUES
        shift = {"file_total_parts": 1, "limit": 1, "access_hash": 1, "volume_id": 2, "secret": 3}.get(field_name, 0)
        return values[(variant + shift) % len(values)]
    if type_name == "bytes":
        return bytes((index + variant) & 0xFF for index in range(_BYTE_LENGTHS[variant]))
    if type_name == "string":
        return ("Télégram-" + field_name) * variant
    if type_name == "InputFileLocation":
        factories: tuple[Callable[[], object], ...] = (
            lambda: types.InputTakeoutFileLocation(),
            lambda: types.InputEncryptedFileLocation(id=1, access_hash=-2),
            lambda: types.InputDocumentFileLocation(id=3, access_hash=4, file_reference=b"ref", thumb_size="x"),
            lambda: types.InputPhotoFileLocation(id=5, access_hash=6, file_reference=b"photo", thumb_size="y"),
            lambda: types.InputSecureFileLocation(id=7, access_hash=8),
        )
        return factories[variant]()
    if type_name == "InputWebFileLocation":
        return types.InputWebFileLocation(url=f"https://example.invalid/{variant}", access_hash=_LONG_VALUES[variant])
    if type_name == "storage.FileType":
        classes = (
            types.StorageFileUnknown,
            types.StorageFileJpeg,
            types.StorageFilePng,
            types.StorageFileMp4,
            types.StorageFileWebp,
        )
        return classes[variant]()
    raise AssertionError(f"missing fast-path test value for {type_name!r}")


def _service_object(name: str, variant: int) -> object:
    msg_ids = tuple(_LONG_VALUES[: variant + 1])
    payload = bytes((index + variant) & 0xFF for index in range(_BYTE_LENGTHS[variant]))
    services: dict[str, object] = {
        "msgs_ack": MsgsAck(msg_ids=msg_ids),
        "msgs_state_req": MsgsStateReq(msg_ids=msg_ids),
        "msgs_state_info": MsgsStateInfo(
            req_msg_id=_LONG_VALUES[variant],
            info=bytes((index & 0xF8) | (1 + index % 4) for index in range(len(payload))),
        ),
        "msg_resend_req": MsgResendReq(msg_ids=msg_ids),
        "msg_container": MessageContainer(
            messages=(
                MessageContainerItem(
                    msg_id=_LONG_VALUES[variant],
                    seq_no=(0, 1, 2**31 - 1, 2**31 - 2, 123456)[variant],
                    body=Pong(msg_id=variant, ping_id=-variant),
                ),
            )
        ),
        "gzip_packed": GzipPacked(packed_data=payload),
        "pong": Pong(msg_id=_LONG_VALUES[variant], ping_id=_LONG_VALUES[(variant + 1) % len(_LONG_VALUES)]),
        "bad_msg_notification": BadMsgNotification(
            bad_msg_id=_LONG_VALUES[variant], bad_msg_seq_no=_INT_VALUES[variant], error_code=variant
        ),
        "bad_server_salt": BadServerSalt(
            bad_msg_id=_LONG_VALUES[variant],
            bad_msg_seq_no=_INT_VALUES[variant],
            error_code=variant,
            new_server_salt=(1 << 64) - 1 - variant,
        ),
        "rpc_result": RpcResult(req_msg_id=_LONG_VALUES[variant], result=payload),
    }
    return services[name]


@pytest.mark.parametrize("buffer", [bytearray(b"part"), memoryview(b"part")])
def test_generated_upload_accepts_byte_buffers(buffer: bytearray | memoryview) -> None:
    obj = functions.UploadSaveFilePart(file_id=1, file_part=2, bytes=buffer)
    assert obj.serialize() == bytes.fromhex("21a604b3 0100000000000000 02000000 0470617274000000")


@pytest.mark.parametrize("token", [0xFFFFFFFF, 0x7DA07EC9])
def test_download_file_rejects_unknown_or_wrong_storage_type(token: int) -> None:
    payload = types.UploadFile.CONSTRUCTOR_ID.to_bytes(4, "little") + token.to_bytes(4, "little") + bytes(8)
    with pytest.raises(TLCodecError):
        types.UploadFile.deserialize(payload)


def test_repeated_empty_tokens_create_fresh_objects_and_recheck_the_field_type() -> None:
    cls = types.StorageFileUnknown
    first = fast.materialize_empty_object(cls.CONSTRUCTOR_ID, cls.RESULT_TYPE)
    second = fast.materialize_empty_object(cls.CONSTRUCTOR_ID, cls.RESULT_TYPE)
    assert first == second == cls()
    assert first is not second
    with pytest.raises(TLCodecError, match="expected InputPeer"):
        fast.materialize_empty_object(cls.CONSTRUCTOR_ID, "InputPeer")
    with pytest.raises(TLCodecError, match="non-empty"):
        fast.materialize_empty_object(types.InputPeerUser.CONSTRUCTOR_ID)
    with pytest.raises(TLCodecError, match="integer"):
        fast.materialize_empty_object("invalid")


@pytest.mark.parametrize("name", ["msgs_ack", "msgs_state_req", "msg_resend_req"])
def test_native_service_vectors_limit_ids_without_limiting_ordinary_long_vectors(name: str) -> None:
    pytest.importorskip("miniproto._native")
    constructor_id = _SERVICE_IDS[name]
    ids = tuple(range(8192))
    payload = encode_vector(ids, "long")
    assert fast.encode_fast(constructor_id, (ids,), boxed=False) == payload
    assert fast.decode_fast(constructor_id, payload, boxed=False) == ((ids,), len(payload))

    oversized = (*ids, 8192)
    encoded = encode_vector(oversized, "long")
    assert decode_vector(encoded, 0, "long") == (oversized, len(encoded))
    with pytest.raises(ValueError, match="8192"):
        fast.encode_fast(constructor_id, (oversized,), boxed=False)
    with pytest.raises(ValueError, match="8192"):
        fast.decode_fast(constructor_id, encoded, boxed=False)


@pytest.mark.parametrize(
    "status", [b"\x00", b"\x05", b"\x86", b"\xff", b"\x04" * 8193], ids=["zero", "five", "six", "seven", "oversized"]
)
def test_native_state_info_checks_base_status_and_count(status: bytes) -> None:
    pytest.importorskip("miniproto._native")
    constructor_id = _SERVICE_IDS["msgs_state_info"]
    with pytest.raises(ValueError):
        fast.encode_fast(constructor_id, (17, status))
    with pytest.raises(ValueError):
        fast.decode_fast(constructor_id, struct.pack("<Iq", constructor_id, 17) + encode_bytes(status))


def test_native_state_info_accepts_maximum_statuses_and_all_documented_flags() -> None:
    pytest.importorskip("miniproto._native")
    constructor_id = _SERVICE_IDS["msgs_state_info"]
    statuses = bytes(flags | state for flags in range(0, 256, 8) for state in range(1, 5)) * 64
    wire = struct.pack("<Iq", constructor_id, 17) + encode_bytes(statuses)
    assert fast.encode_fast(constructor_id, (17, statuses)) == wire
    assert fast.decode_fast(constructor_id, wire) == ((17, statuses), len(wire))


def test_native_bare_fieldless_constructor_validates_its_initial_offset() -> None:
    pytest.importorskip("miniproto._native")
    constructor_id = types.InputTakeoutFileLocation.CONSTRUCTOR_ID
    assert fast.decode_fast(constructor_id, b"x", 1, boxed=False) == ((), 1)
    with pytest.raises(ValueError):
        fast.decode_fast(constructor_id, b"x", 2, boxed=False)


def test_mutable_buffer_falls_back_to_python_before_calling_native() -> None:
    constructor_id = functions.UploadSaveFilePart.CONSTRUCTOR_ID
    request = functions.UploadSaveFilePart(file_id=1, file_part=2, bytes=b"part")
    data = bytearray(request.serialize())
    assert fast.decode_fast(constructor_id, data) is None
    assert type(request).deserialize(cast(Any, data)) == request


@pytest.mark.parametrize(
    ("count", "seq_no", "body"), [(1025, 3, b"data"), (1, -1, b"data"), (1, 3, b""), (1, 3, b"x"), (1, 3, b"12345")]
)
def test_native_container_rejects_invalid_count_sequence_or_body_length(count: int, seq_no: int, body: bytes) -> None:
    pytest.importorskip("miniproto._native")
    constructor_id = _SERVICE_IDS["msg_container"]
    header = struct.pack("<Ii", constructor_id, count)
    item = struct.pack("<qii", 17, seq_no, len(body)) + body
    with pytest.raises(ValueError):
        fast.encode_fast(constructor_id, (((17, seq_no, body),) * count,))
    with pytest.raises(ValueError):
        fast.decode_fast(constructor_id, header + item * count)


@pytest.mark.parametrize("count", [0, 1024])
def test_native_container_accepts_empty_and_maximum_batches(count: int) -> None:
    pytest.importorskip("miniproto._native")
    constructor_id = _SERVICE_IDS["msg_container"]
    messages = tuple((index, index * 2, b"data") for index in range(count))
    encoded = fast.encode_fast(constructor_id, (messages,))
    assert encoded is not None
    assert fast.decode_fast(constructor_id, encoded) == ((messages,), len(encoded))


@pytest.mark.parametrize("boxed", [False, True])
def test_native_container_keeps_wire_order_and_snapshots_mutable_bodies(boxed: bool) -> None:
    pytest.importorskip("miniproto._native")
    constructor_id = _SERVICE_IDS["msg_container"]
    body = bytearray(b"tiny")
    messages = ((17, 1, bytes(range(256)) * 2048), (19, 2, body), (21, 3, [0, 1, 2, 3]))
    header = struct.pack("<Ii", constructor_id, len(messages)) if boxed else struct.pack("<i", len(messages))
    expected = header + b"".join(struct.pack("<qii", mid, seq, len(data)) + bytes(data) for mid, seq, data in messages)
    output = fast.encode_fast(constructor_id, (messages,), boxed=boxed)
    body[:] = b"changed"
    assert output == expected


def test_native_container_checks_actual_count_even_for_a_misleading_sequence() -> None:
    pytest.importorskip("miniproto._native")

    class MisreportedCount(list[tuple[int, int, bytes]]):
        def __len__(self) -> int:
            return 1

    messages = MisreportedCount([(17, 1, b"body")] * 1025)
    with pytest.raises(ValueError, match="1024"):
        fast.encode_fast(_SERVICE_IDS["msg_container"], (messages,))


@pytest.mark.parametrize("as_memoryview", [False, True])
@pytest.mark.parametrize("wire", [b"\xfe\x01\x00\x00x\x00\x00\x00", b"\x01x\x00\x01"])
def test_generated_bytes_decode_rejects_noncanonical_header_and_padding(as_memoryview: bool, wire: bytes) -> None:
    request = functions.UploadSaveFilePart
    payload = struct.pack("<Iqi", request.CONSTRUCTOR_ID, 1, 2) + wire
    with pytest.raises(ValueError):
        request.deserialize(memoryview(payload) if as_memoryview else payload)


@pytest.mark.parametrize("use_native", [False, True])
def test_generated_upload_512_kib_memoryview_keeps_exact_payload_and_offset(
    use_native: bool, monkeypatch: pytest.MonkeyPatch
) -> None:
    if use_native:
        monkeypatch.setattr(native, "_native_impl", pytest.importorskip("miniproto._native"))
    else:
        monkeypatch.setattr(native, "_native_impl", _native_fallback)
        monkeypatch.setattr(fast, "_native_encode", None)
        monkeypatch.setattr(fast, "_native_decode", None)
    raw = bytes(range(256)) * 2048
    part = memoryview(b"pre" + raw + b"tail")[3:-4]
    request = functions.UploadSaveFilePart(file_id=1, file_part=2, bytes=part)
    expected = struct.pack("<Iqi", request.CONSTRUCTOR_ID, 1, 2) + bytes.fromhex("fe000008") + raw
    assert request.serialize() == expected
    assert type(request).deserialize(expected) == request
    assert type(request).deserialize(memoryview(expected)) == request


@pytest.mark.parametrize("use_native", [False, True])
@pytest.mark.parametrize("boxed", [False, True])
def test_upload_byte_fields_preserve_view_shape_padding_and_snapshot_semantics(
    use_native: bool, boxed: bool, monkeypatch: pytest.MonkeyPatch
) -> None:
    if use_native:
        pytest.importorskip("miniproto._native")
    else:
        monkeypatch.setattr(fast, "_native_encode", None)
        monkeypatch.setattr(native, "_native_impl", _native_fallback)
    payload = bytearray(range(256))
    views = (
        memoryview(payload)[:0:2],
        memoryview(payload)[:253],
        memoryview(payload)[1:-1],
        memoryview(payload).cast("H"),
        memoryview(payload).cast("B", [16, 16]),
        memoryview(payload).cast("b")[::-3],
    )
    cls: Any = functions.UploadSaveBigFilePart
    prefix = struct.pack("<I", cls.CONSTRUCTOR_ID) if boxed else b""
    prefix += struct.pack("<qii", 123, 4, 9)
    snapshots = []
    for view in views:
        raw = view.tobytes()
        header = bytes((len(raw),)) if len(raw) < 254 else b"\xfe" + len(raw).to_bytes(3, "little")
        expected = prefix + header + raw + bytes(-(len(header) + len(raw)) % 4)
        request = cls(file_id=123, file_part=4, file_total_parts=9, bytes=view)
        snapshots.append((request._serialize(boxed=boxed), expected))
    payload[:] = bytes(len(payload))
    for result, expected in snapshots:
        assert type(result) is bytes
        assert result == expected
