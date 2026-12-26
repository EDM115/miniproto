from __future__ import annotations

import gzip
import json
import struct
import sys
from collections import defaultdict
from collections.abc import Callable, Iterator
from dataclasses import dataclass, replace
from pathlib import Path
from subprocess import run
from types import ModuleType
from typing import Any, Literal

import pytest

import miniproto._native_fallback as fallback
from miniproto import _native_fallback
from miniproto.crypto import native
from miniproto.invoke import decode_result_payload
from miniproto.mtproto.codec import GzipPacked
from miniproto.raw import functions, types
from miniproto.raw.base import TLConstructor, TLField, TLFlagGroup, TLObject, TLRequest
from miniproto.tl import (
    TLCodecError,
    UnknownConstructorError,
    decode_object,
    decode_vector,
    deserialize_object,
    encode_vector,
    fast,
    serialize_object,
)
from miniproto.tl import codec as tl_codec
from miniproto.tl.codec import decode_value


def test_raw_facades_load_and_cache_only_requested_shards() -> None:
    probe = run(
        [
            sys.executable,
            "-c",
            (
                "import sys;"
                "from concurrent.futures import ThreadPoolExecutor;"
                "prefixes=('miniproto.raw._types_shards.','miniproto.raw._function_shards.');"
                "assert not [name for name in sys.modules if name.startswith(prefixes)];"
                "from miniproto.raw import functions,types;"
                "executor=ThreadPoolExecutor(max_workers=2);"
                "resolved=tuple(executor.map(lambda _index:types.BoolTrue,range(2)));"
                "executor.shutdown();"
                "assert resolved[0] is resolved[1] is types.BoolTrue;"
                "assert types.BoolTrue.__module__ == 'miniproto.raw.types';"
                "assert functions.help.GetConfig is functions.HelpGetConfig;"
                "assert 'BoolTrue' in dir(types);"
                "assert 'help' in dir(functions);"
                "assert 'miniproto.raw._types_shards.bucket_53' in sys.modules;"
                "assert 'miniproto.raw._function_shards.bucket_11' in sys.modules;"
                "assert not hasattr(types,'NoSuchRawType')"
            ),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    assert probe.returncode == 0


def test_constructor_decode_lazily_imports_only_owner_shard() -> None:
    before = {
        name
        for name in sys.modules
        if name.startswith(("miniproto.raw._types_shards.", "miniproto.raw._function_shards."))
    }

    decoded, offset = decode_object(bytes.fromhex("c97ea07d"))

    after = {
        name
        for name in sys.modules
        if name.startswith(("miniproto.raw._types_shards.", "miniproto.raw._function_shards."))
    }
    assert offset == 4
    assert decoded == types.InputPeerSelf()
    owner_shard = "miniproto.raw._types_shards.bucket_09"
    assert owner_shard in after
    assert after - before <= {owner_shard}


def test_constructor_decode_caches_resolved_class_for_direct_lookup() -> None:
    constructor_id = types.InputPeerSelf.CONSTRUCTOR_ID
    tl_codec._constructor_class_cache.clear()

    decoded, offset = decode_object(bytes.fromhex("c97ea07d"))

    assert offset == 4
    assert type(decoded) is types.InputPeerSelf
    assert tl_codec._constructor_class_cache == {constructor_id: types.InputPeerSelf}


def test_public_raw_classes_pickle_through_facades_in_fresh_process() -> None:
    producer = run(
        [
            sys.executable,
            "-c",
            (
                "import base64,json,pickle;"
                "from miniproto.raw import functions,types;"
                "values=(types.InputPeerSelf(),functions.help.GetConfig());"
                "print(json.dumps([base64.b64encode(pickle.dumps(value)).decode() for value in values]))"
            ),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    consumer = run(  # noqa: S603 - executes the running interpreter with fixed code and test data.
        [
            sys.executable,
            "-c",
            (
                "import base64,json,pickle,sys;"
                "payloads=json.loads(sys.argv[1]);"
                "values=[pickle.loads(base64.b64decode(payload)) for payload in payloads];"
                "from miniproto.raw import functions,types;"
                "assert type(values[0]) is types.InputPeerSelf;"
                "assert type(values[1]) is functions.help.GetConfig is functions.HelpGetConfig;"
                "assert type(values[0]).__module__ == 'miniproto.raw.types';"
                "assert type(values[1]).__module__ == 'miniproto.raw.functions';"
                "assert '_shards' not in repr(type(values[0]));"
                "assert '_shards' not in repr(type(values[1]))"
            ),
            producer.stdout.strip(),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    assert consumer.returncode == 0


def test_generated_empty_constructor_serializes_constructor_id() -> None:
    assert types.BoolTrue().serialize() == bytes.fromhex("b5757299")
    assert types.BoolTrue.deserialize(bytes.fromhex("b5757299")) == types.BoolTrue()


def test_generated_flags_and_vectors_roundtrip_from_real_schema_type() -> None:
    user = types.User(
        self_=True,
        contact=True,
        mutual_contact=False,
        deleted=False,
        bot=False,
        bot_chat_history=False,
        bot_nochats=False,
        verified=True,
        restricted=False,
        min=False,
        bot_inline_geo=False,
        support=False,
        scam=False,
        apply_min_photo=False,
        fake=False,
        bot_attach_menu=False,
        premium=True,
        attach_menu_enabled=False,
        bot_can_edit=False,
        close_friend=False,
        stories_hidden=False,
        stories_unavailable=False,
        contact_require_premium=False,
        bot_business=False,
        bot_has_main_app=False,
        id=12345,
        access_hash=99,
        first_name="Ada",
        last_name=None,
        username="ada",
        phone=None,
        photo=None,
        status=None,
        bot_info_version=None,
        restriction_reason=None,
        bot_inline_placeholder=None,
        lang_code=None,
        emoji_status=None,
        usernames=None,
        stories_max_id=None,
        color=None,
        profile_color=None,
        bot_active_users=None,
        bot_verification_icon=None,
        send_paid_messages_stars=None,
    )
    encoded = user.serialize()
    decoded = types.User.deserialize(encoded)
    assert decoded == user


def test_generated_nested_object_and_vector_request_roundtrip() -> None:
    request = functions.users.GetUsers(id=(types.InputUserSelf(), types.InputUserEmpty()))
    encoded = request.serialize()
    decoded = functions.users.GetUsers.deserialize(encoded)
    assert decoded == request
    dynamic, offset = decode_object(encoded)
    assert dynamic == request
    assert offset == len(encoded)


@pytest.mark.parametrize("offset", [-16, -1, 1, 2**64])
def test_adjacent_fixed_fields_reject_negative_and_truncated_bare_offsets(offset: int) -> None:
    value = types.InputPeerUser(user_id=42, access_hash=-99)
    wire = serialize_object(value, boxed=False)
    cls: Any = type(value)
    for data in (wire, memoryview(wire)):
        with pytest.raises(ValueError):
            deserialize_object(type(value), data, offset, boxed=False)
        with pytest.raises(ValueError, match="TL data ended"):
            cls._deserialize(data, offset, boxed=False)


def test_decode_object_reuses_constructor_map() -> None:
    cache_clear = getattr(tl_codec._constructor_maps, "cache_clear", None)
    if callable(cache_clear):
        cache_clear()
    assert tl_codec._constructor_maps() is tl_codec._constructor_maps()


def test_deserialize_object_can_decode_unboxed_payload_for_known_class() -> None:
    peer = types.InputPeerUser(user_id=42, access_hash=99)
    decoded, offset = deserialize_object(types.InputPeerUser, serialize_object(peer, boxed=False), boxed=False)
    assert decoded == peer
    assert offset == 16


def test_public_vector_codec_fast_paths_int_and_long_vectors() -> None:
    int_values = tuple(range(-50, 50))
    encoded_ints = encode_vector(int_values, "int")
    decoded_ints, int_offset = decode_vector(encoded_ints, 0, "int")
    assert decoded_ints == int_values
    assert int_offset == len(encoded_ints)

    long_values = (-1, 0, 1, 2**40, -(2**40))
    encoded_longs = encode_vector(long_values, "long")
    decoded_longs, long_offset = decode_vector(encoded_longs, 0, "long")
    assert decoded_longs == long_values
    assert long_offset == len(encoded_longs)


@pytest.mark.parametrize(("item_type", "width"), [("int", 4), ("long", 8)])
@pytest.mark.parametrize("as_memoryview", [False, True])
def test_public_primitive_vector_decode_rejects_count_exceeding_remaining_payload(
    item_type: str, width: int, as_memoryview: bool
) -> None:
    prefix = b"prefix"
    data = (
        prefix
        + tl_codec.VECTOR_CONSTRUCTOR_ID.to_bytes(4, "little")
        + (2).to_bytes(4, "little", signed=True)
        + bytes(width * 2 - 1)
    )
    encoded = memoryview(data) if as_memoryview else data

    with pytest.raises(ValueError, match="vector count exceeds remaining payload"):
        decode_vector(encoded, len(prefix), item_type)


@pytest.mark.parametrize("item_type", ["int", "long"])
@pytest.mark.parametrize("as_memoryview", [False, True])
def test_public_primitive_vector_decode_rejects_maximum_count_without_payload(
    item_type: str, as_memoryview: bool
) -> None:
    data = tl_codec.VECTOR_CONSTRUCTOR_ID.to_bytes(4, "little") + (2**31 - 1).to_bytes(4, "little", signed=True)
    encoded = memoryview(data) if as_memoryview else data

    with pytest.raises(ValueError, match="vector count exceeds remaining payload"):
        decode_vector(encoded, 0, item_type)


@pytest.mark.parametrize(("item_type", "values"), [("int", (-2, 0, 3)), ("long", (-(2**40), 0, 2**40))])
@pytest.mark.parametrize("as_memoryview", [False, True])
def test_public_primitive_vector_decode_preserves_trailing_byte_offset(
    item_type: str, values: tuple[int, ...], as_memoryview: bool
) -> None:
    prefix = b"pre"
    encoded_vector = encode_vector(values, item_type)
    data = prefix + encoded_vector + b"trailing"
    encoded = memoryview(data) if as_memoryview else data

    decoded, offset = decode_vector(encoded, len(prefix), item_type)

    assert decoded == values
    assert offset == len(prefix) + len(encoded_vector)


@pytest.mark.parametrize("item_type", ["int", "long"])
@pytest.mark.parametrize("offset", [-1, 1, 7, 2**63])
@pytest.mark.parametrize("as_memoryview", [False, True])
def test_public_primitive_vector_decode_normalizes_invalid_offsets(
    item_type: str, offset: int, as_memoryview: bool
) -> None:
    data = tl_codec.VECTOR_CONSTRUCTOR_ID.to_bytes(4, "little") + (0).to_bytes(4, "little", signed=True)
    encoded = memoryview(data) if as_memoryview else data

    with pytest.raises(ValueError, match="TL data ended before the requested value could be decoded"):
        decode_vector(encoded, offset, item_type)


# Layer 230 declarations: https://raw.githubusercontent.com/tdlib/td/105481a3da3668e68ee12973dc60541ec013036a/td/generate/scheme/telegram_api.tl
# Golden bytes are hand-derived using https://core.telegram.org/mtproto/serialize
# fmt: off
@pytest.mark.parametrize(
    ("additional", "expected_hex"),
    [(False, "614cace3 00000000 03616263"), (True, "614cace3 01000000 03616263")],
)
def test_layer230_bot_username_request_encodes_additional_flag(additional: bool, expected_hex: str) -> None:
    _assert_layer230_wire(functions.BotsCheckUsername(username="abc", additional=additional), expected_hex)


@pytest.mark.parametrize(
    ("deletable", "expired", "expected_hex"),
    [(True, False, "473607b4 04000000 03616263"), (False, True, "473607b4 08000000 03616263")],
)
def test_layer230_username_flags_have_distinct_wire_bits(deletable: bool, expired: bool, expected_hex: str) -> None:
    _assert_layer230_wire(types.Username(username="abc", deletable=deletable, expired=expired), expected_hex)


@pytest.mark.parametrize(
    ("except_ids", "expected_hex"),
    [
        (None, "c0154f64 00000000 04030201 03616263"),
        ((), "c0154f64 01000000 15c4b51c 00000000 04030201 03616263"),
        ((0x0102030405060708, -2), "c0154f64 01000000 15c4b51c 02000000 0807060504030201 feffffffffffffff 04030201 03616263"),
    ],
)
def test_layer230_firebase_login_places_optional_long_vector_before_api_fields(except_ids: tuple[int, ...] | None, expected_hex: str) -> None:
    request = functions.AuthInitFirebasePnvLogin(except_ids=except_ids, api_id=0x01020304, api_hash="abc")
    _assert_layer230_wire(request, expected_hex)


@pytest.mark.parametrize("kind", ["verification", "settings", "request"])
def test_layer230_bot_verification_descriptions_are_boxed_text_with_entities(kind: str) -> None:
    description = types.TextWithEntities(text="abc", entities=(types.MessageEntityBold(offset=1, length=2),))
    description_hex = "46311f75 03616263 15c4b51c 01000000 c90b61bd 01000000 02000000"
    if kind == "verification":
        value = types.BotVerification(bot_id=0x0102030405060708, icon=0x1112131415161718, description=description)
        expected_hex = "d90e2ef7 0807060504030201 1817161514131211 " + description_hex
    elif kind == "settings":
        value = types.BotVerifierSettings(can_modify_custom_description=True, icon=0x1112131415161718, company="XYZ", custom_description=description)
        expected_hex = "ffef2aa1 03000000 1817161514131211 0358595a " + description_hex
    else:
        value = functions.BotsSetCustomVerification(enabled=True, peer=types.InputPeerSelf(), custom_description=description)
        expected_hex = "576794f4 06000000 c97ea07d " + description_hex
    _assert_layer230_wire(value, expected_hex)


def test_layer230_wallet_update_dispatch_preserves_nested_state_and_wire_offset() -> None:
    value = types.UpdateWalletState(state=types.WalletState(backup_enabled=True, can_enable_backup=True, address="abc", public_key=b"\x10\x20", balance=0x0102030405060708))
    _assert_layer230_wire(value, "aaf2c36a 6b34c595 05000000 03616263 02102000 0807060504030201")


def test_layer230_removed_firebase_passkey_constructor_is_not_decodable() -> None:
    with pytest.raises(tl_codec.TLCodecError, match="unknown TL constructor 0x5b1ccb28"):
        decode_object(bytes.fromhex("28cb1c5b 03616263"))


def _assert_layer230_wire(value: TLObject, expected_hex: str) -> None:
    expected = bytes.fromhex(expected_hex)
    assert value.serialize() == expected
    assert type(value).deserialize(expected) == value
    decoded, offset = decode_object(b"head" + expected + b"tail", 4)
    assert decoded == value
    assert offset == 4 + len(expected)
# fmt: on


def test_layer234_star_gift_withdrawal_preserves_reserved_flags_word() -> None:
    request = functions.PaymentsGetStarGiftWithdrawalUrl(
        stargift=types.InputSavedStarGiftUser(msg_id=42), tmp_password=b"abc"
    )
    payload = bytes.fromhex("7b81cac8 00000000 95972769 2a000000 03616263")
    assert request.serialize() == payload
    assert type(request).deserialize(payload) == request
    assert type(request).deserialize(payload[:4] + bytes.fromhex("00000080") + payload[8:]) == request


def _vector_header(count: int) -> bytes:
    return bytes.fromhex("15c4b51c") + count.to_bytes(4, "little", signed=True)


@pytest.fixture(params=["native", "fallback"])
def _vector_backend(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> None:
    implementation = pytest.importorskip("miniproto._native") if request.param == "native" else _native_fallback
    monkeypatch.setattr(native, "_native_impl", implementation)


@pytest.mark.parametrize("item_type", ["true", " true ", "!true", "(true)", "!((true))"])
@pytest.mark.parametrize("count", [0, 1, 2**31 - 1])
@pytest.mark.usefixtures("_vector_backend")
def test_true_vectors_are_rejected_before_decoding_any_item(monkeypatch: pytest.MonkeyPatch, item_type: str, count: int) -> None:  # fmt: skip
    def forbidden_decode(*args: object) -> None:
        pytest.fail("true vector rejection must precede element decoding")

    monkeypatch.setattr(tl_codec, "decode_value", forbidden_decode)

    with pytest.raises(TLCodecError, match="zero-width true"):
        decode_vector(_vector_header(count), 0, item_type)


@pytest.mark.parametrize("expression", ["Vector<true>", "vector true", "!(Vector<(true)>)", "Vector<Vector<true>>", "(vector vector true)"])  # fmt: skip
@pytest.mark.parametrize("as_memoryview", [False, True])
@pytest.mark.usefixtures("_vector_backend")
def test_true_vectors_are_rejected_through_value_and_rpc_decoders(monkeypatch: pytest.MonkeyPatch, expression: str, as_memoryview: bool) -> None:  # fmt: skip
    # Resolve the lazy RPC error shard before it can import the temporary decoder below
    _ = types.Error.CONSTRUCTOR_ID
    decode_value = tl_codec.decode_value

    def guarded_decode(type_name: str, data: bytes | memoryview, offset: int) -> tuple[Any, int]:
        if "ector" not in type_name:
            pytest.fail("true vector rejection must precede element decoding")
        return decode_value(type_name, data, offset)

    monkeypatch.setattr(tl_codec, "decode_value", guarded_decode)
    data = _vector_header(2**31 - 1)
    if expression.count("ector") == 2:
        data = _vector_header(1) + data
    encoded = memoryview(data) if as_memoryview else data

    with pytest.raises(TLCodecError, match="zero-width true"):
        decode_value(expression, encoded, 0)
    with pytest.raises(TLCodecError, match="zero-width true"):
        decode_result_payload(encoded, expression)


@pytest.mark.parametrize("item_type", ["true", " true ", "!true", "(true)", "!((true))"])
@pytest.mark.usefixtures("_vector_backend")
def test_true_vector_encoder_rejects_type_before_consuming_items(item_type: str) -> None:
    def forbidden_items() -> Iterator[bool]:
        pytest.fail("true vector rejection must precede iterable consumption")
        yield True

    with pytest.raises(TLCodecError, match="zero-width true"):
        encode_vector(forbidden_items(), item_type)
    with pytest.raises(TLCodecError, match="zero-width true"):
        encode_vector((), item_type)


@pytest.mark.parametrize("expression", ["Vector<true>", "vector true", "!(Vector<(true)>)", "Vector<Vector<true>>", "(vector vector true)"])  # fmt: skip
@pytest.mark.usefixtures("_vector_backend")
def test_value_encoder_rejects_nested_true_vectors(expression: str) -> None:
    values = ((True,),) if expression.count("ector") == 2 else (True,)

    with pytest.raises(TLCodecError, match="zero-width true"):
        tl_codec.encode_value(expression, values)


@pytest.mark.usefixtures("_vector_backend")
def test_standalone_true_and_optional_true_flags_keep_zero_width_semantics() -> None:
    assert tl_codec.encode_value("true", True) == b""
    assert tl_codec.decode_value("true", b"prefix", 6) == (True, 6)
    username = types.Username(username="abc", deletable=True, expired=False)
    encoded = bytes.fromhex("473607b4 04000000 03616263")

    assert username.serialize() == encoded
    assert types.Username.deserialize(encoded) == username


@pytest.mark.parametrize(
    ("item_type", "body", "expected"),
    [
        ("Bool", bytes.fromhex("b5757299 379779bc"), (True, False)),
        ("string", bytes.fromhex("01610000 00000000"), ("a", "")),
        ("InputPeer", bytes.fromhex("c97ea07d ea183b7f"), (types.InputPeerSelf(), types.InputPeerEmpty())),
        ("Vector<int>", bytes.fromhex("15c4b51c 00000000 15c4b51c 01000000 fdffffff"), ((), (-3,))),
        ("int", bytes.fromhex("fdffffff 07000000"), (-3, 7)),
        ("#", bytes.fromhex("fdffffff 07000000"), (2**32 - 3, 7)),
        ("long", bytes.fromhex("fdffffffffffffff 0700000000000000"), (-3, 7)),
    ],
)
@pytest.mark.parametrize("as_memoryview", [False, True])
@pytest.mark.usefixtures("_vector_backend")
def test_ordinary_vectors_keep_values_and_exact_offsets(item_type: str, body: bytes, expected: tuple[Any, ...], as_memoryview: bool) -> None:  # fmt: skip
    vector = _vector_header(2) + body
    data = b"prefix!!" + vector + b"tail"
    encoded = memoryview(data) if as_memoryview else data

    assert decode_vector(encoded, 8, item_type) == (expected, 8 + len(vector))
    assert encode_vector(expected, item_type) == vector


@pytest.mark.parametrize("item_type", ["Bool", "string", "InputPeer", "Vector<int>", "int", "#", "long"])
@pytest.mark.usefixtures("_vector_backend")
def test_ordinary_empty_vectors_remain_supported(item_type: str) -> None:
    assert decode_vector(_vector_header(0), 0, item_type) == ((), 8)
    assert encode_vector((), item_type) == _vector_header(0)


@pytest.mark.parametrize("item_type", ["Bool", "string", "InputPeer", "Vector<int>", "int", "#", "long"])
@pytest.mark.parametrize("data", [_vector_header(-1), _vector_header(1), _vector_header(0)[:-1]])
@pytest.mark.usefixtures("_vector_backend")
def test_ordinary_vectors_still_reject_negative_and_truncated_counts(item_type: str, data: bytes) -> None:
    with pytest.raises(ValueError):
        decode_vector(data, 0, item_type)


VECTOR_ID = 0x1CB5C415


BytesLike = bytes | bytearray | memoryview


def _vector(values: tuple[int, ...], code: str = "i") -> bytes:
    return struct.pack("<Ii", VECTOR_ID, len(values)) + struct.pack(f"<{len(values)}{code}", *values)


@pytest.fixture(params=["native", "fallback"])
def backend(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    implementation = pytest.importorskip("miniproto._native") if request.param == "native" else fallback
    monkeypatch.setattr(native, "_native_impl", implementation)
    return implementation


@pytest.mark.parametrize(
    ("kind", "code", "values"),
    [("int", "i", (-(2**31), 0x10203, 2**31 - 1)), ("long", "q", (-(2**63), 2**40 + 7, 2**63 - 1))],
)
@pytest.mark.parametrize("buffer_type", [bytes, bytearray, memoryview])
def test_vector_decoders_preserve_signed_values_and_nonzero_offsets(
    backend: ModuleType, kind: str, code: str, values: tuple[int, ...], buffer_type: Callable[[bytes], BytesLike]
) -> None:
    encoded = _vector(values, code)
    data = buffer_type(b"pre" + encoded + bytes(8192))

    decoded, offset = getattr(native, f"tl_decode_{kind}_vector")(data, 3)

    assert decoded == values
    assert offset == 3 + len(encoded)


@pytest.mark.parametrize(("kind", "code"), [("int", "i"), ("long", "q")])
@pytest.mark.parametrize("buffer_type", [bytes, bytearray, memoryview, list])
def test_direct_native_vector_bindings_keep_supported_input_types(
    kind: str, code: str, buffer_type: Callable[[bytes], object]
) -> None:
    extension = pytest.importorskip("miniproto._native")
    encoded = _vector((-65_537, 0x10203, -7), code)

    values, offset = getattr(extension, f"tl_decode_{kind}_vector")(buffer_type(b"pre" + encoded + b"tail"), 3)

    assert tuple(values) == (-65_537, 0x10203, -7)
    assert offset == 3 + len(encoded)


@pytest.mark.parametrize(("kind", "code", "limit"), [("int", "i", 1 << 31), ("long", "q", 1 << 63)])
def test_vector_encoders_keep_sequence_semantics_and_check_every_value(
    backend: ModuleType, kind: str, code: str, limit: int
) -> None:
    values = (-limit, 5, limit - 1) * 1024
    expected = _vector(values, code)
    encode = getattr(backend, f"tl_encode_{kind}_vector")
    assert encode(values) == expected
    assert encode(list(values)) == expected
    assert encode_vector(iter(values), kind) == expected
    for invalid in (-limit - 1, limit):
        with pytest.raises((OverflowError, struct.error)):
            encode((*values, invalid))


@pytest.mark.parametrize("boxed", [False, True])
@pytest.mark.parametrize(
    ("kind", "code", "values"),
    [
        ("int", "i", (-(1 << 31), 0, (1 << 31) - 1)),
        ("long", "q", (-(1 << 63), 0, (1 << 63) - 1)),
        ("#", "I", (0, 1 << 31, (1 << 32) - 1)),
        ("double", "d", (-1.25, 0.0, 9.5)),
    ],
)
def test_fixed_vectors_use_byte_offsets_for_typed_and_strided_views(
    backend: ModuleType, boxed: bool, kind: str, code: str, values: tuple[int | float, ...]
) -> None:
    header = _vector_header(len(values)) if boxed else struct.pack("<i", len(values))
    expected = header + struct.pack(f"<{len(values)}{code}", *values)
    assert encode_vector(iter(values), kind, boxed=boxed) == expected
    data = b"pre" + expected + b"!"
    padded = bytearray(len(data) * 2)
    padded[::2] = data
    for view in (memoryview(data).cast("I"), memoryview(data).cast("B", [len(data) // 4, 4]), memoryview(padded)[::2]):
        assert decode_vector(view, 3, kind, boxed=boxed) == (values, 3 + len(expected))
        if boxed and kind in ("int", "long"):
            assert getattr(backend, f"tl_decode_{kind}_vector")(view, 3) == (values, 3 + len(expected))
    with pytest.raises(ValueError, match="vector count exceeds remaining payload"):
        decode_vector(expected[:-1], 0, kind, boxed=boxed)


@pytest.mark.parametrize("boxed", [False, True])
@pytest.mark.parametrize("kind", ["bool", "Bool"])
def test_boolean_vectors_reject_non_booleans_and_report_the_bad_constructor(boxed: bool, kind: str) -> None:
    header = _vector_header(2) if boxed else struct.pack("<i", 2)
    start = header + tl_codec.encode_bool(True)
    with pytest.raises(TLCodecError, match="expected Bool"):
        encode_vector((True, 1), kind, boxed=boxed)
    with pytest.raises(UnknownConstructorError) as unknown:
        decode_vector(start + struct.pack("<I", 0xDEADBEEF), 0, kind, boxed=boxed)
    assert unknown.value.constructor_id == 0xDEADBEEF
    with pytest.raises(TLCodecError, match="expected Bool"):
        decode_vector(start + types.InputPeerSelf().serialize(), 0, kind, boxed=boxed)


def test_object_vector_dispatch_rechecks_mixed_data_and_request_types() -> None:
    peer = types.InputPeerSelf()
    request = functions.HelpGetConfig()
    mixed = (True, peer, False)
    wire = encode_vector(mixed, "Object")
    assert decode_vector(wire, 0, "Object") == (mixed, len(wire))
    for kind, first, wrong in (("InputPeer", peer, request), ("Object", True, request), ("!X", request, peer)):
        with pytest.raises(TLCodecError):
            encode_vector((first, wrong), kind)
        wire = encode_vector((first, first), kind)
        invalid = wire[: 8 + len(tl_codec.encode_value(kind, first))] + wrong.serialize()
        with pytest.raises(TLCodecError):
            decode_vector(invalid, 0, kind)


@pytest.mark.parametrize("boxed", [False, True])
@pytest.mark.parametrize("as_view", [False, True])
def test_fixed_object_vectors_preserve_values_offsets_and_distinct_instances(
    backend: ModuleType, boxed: bool, as_view: bool
) -> None:
    rows = tuple(types.MaskCoords(n=i - 4, x=i / 2, y=-i / 4, zoom=1.5) for i in range(8))
    empty = (types.InputUserSelf(),) * len(rows)
    header = (struct.pack("<I", VECTOR_ID) if boxed else b"") + struct.pack("<i", len(rows))
    records = b"".join(struct.pack("<Iiddd", item.CONSTRUCTOR_ID, item.n, item.x, item.y, item.zoom) for item in rows)
    for kind, values, fields in (
        ("MaskCoords", rows, records),
        ("InputUser", empty, struct.pack("<I", empty[0].CONSTRUCTOR_ID) * len(empty)),
    ):
        wire = header + fields
        assert encode_vector(values, kind, boxed=boxed) == wire
        data = b"pre" + wire + b"tail"
        decoded, end = decode_vector(memoryview(data) if as_view else data, 3, kind, boxed=boxed)
        assert (decoded, end) == (values, len(data) - 4)
        assert len({id(item) for item in decoded}) == len(values)


@pytest.mark.parametrize("tail", [b"", bytes(128)])
def test_fixed_object_vector_resumes_at_shorter_or_longer_constructors(backend: ModuleType, tail: bytes) -> None:
    user = types.InputUser(user_id=2**40, access_hash=-(2**60))
    marker = types.InputUserSelf()
    for first, other in ((user, marker), (marker, user)):
        values = (first, first, first, other, first, other)
        wire = struct.pack("<Ii", VECTOR_ID, len(values)) + b"".join(item.serialize() for item in values)
        assert encode_vector(values, "InputUser") == wire
        assert decode_vector(wire + tail, 0, "InputUser") == (values, len(wire))
        with pytest.raises(ValueError):
            decode_vector(wire[:-1], 0, "InputUser")


def test_fixed_object_vectors_validate_every_constructor_after_matching_prefix(backend: ModuleType) -> None:
    peer = types.InputPeerUser(user_id=-3, access_hash=17)
    prefix = struct.pack("<Ii", VECTOR_ID, 5) + peer.serialize() * 4
    for wrong in (types.InputUser(user_id=8, access_hash=-9), functions.HelpGetConfig()):
        with pytest.raises(TLCodecError, match="expected InputPeer"):
            encode_vector((peer, peer, peer, peer, wrong), "InputPeer")
        with pytest.raises(TLCodecError, match="expected InputPeer"):
            decode_vector(prefix + wrong.serialize() + bytes(32), 0, "InputPeer")
    with pytest.raises(UnknownConstructorError) as error:
        decode_vector(prefix + struct.pack("<I", 0xDEADBEEF) + bytes(32), 0, "InputPeer")
    assert error.value.constructor_id == 0xDEADBEEF


@pytest.mark.parametrize(("kind", "code", "large"), [("int", "i", 2**30 + 3), ("long", "q", 2**50 + 3)])
@pytest.mark.parametrize("buffer_type", [bytes, memoryview])
def test_nested_vectors_keep_empty_fields_and_independent_offsets(
    backend: ModuleType, kind: str, code: str, large: int, buffer_type: Callable[[bytes], bytes | memoryview]
) -> None:
    expected = ((), (-7, large, 19), (3,))
    encoded = struct.pack("<Ii", VECTOR_ID, len(expected)) + b"".join(_vector(values, code) for values in expected)

    values, offset = decode_value(f"Vector<Vector<{kind}>>", buffer_type(b"pre" + encoded + b"tail"), 3)

    assert values == expected
    assert offset == 3 + len(encoded)


def _updates_payload() -> tuple[bytes, types.Updates]:
    items = (
        types.UpdateReadMessagesContents(messages=(), pts=7, pts_count=0),
        types.UpdateStickerSetsOrder(order=(2**40 + 3, -7), masks=True),
        types.UpdateDeleteMessages(messages=(-17, 0x10203), pts=11, pts_count=2),
        types.UpdateStickerSetsOrder(order=(), emojis=True),
    ) * 16
    wire_items = (
        struct.pack("<II", 0xF8227181, 0) + _vector(()) + struct.pack("<ii", 7, 0),
        struct.pack("<II", 0x0BB2D201, 1) + _vector((2**40 + 3, -7), "q"),
        struct.pack("<I", types.UpdateDeleteMessages.CONSTRUCTOR_ID)
        + _vector((-17, 0x10203))
        + struct.pack("<ii", 11, 2),
        struct.pack("<II", 0x0BB2D201, 2) + _vector((), "q"),
    ) * 16
    payload = (
        struct.pack("<IIi", 0x74AE4240, VECTOR_ID, len(items))
        + b"".join(wire_items)
        + _vector(())
        + _vector(())
        + struct.pack("<ii", 123, 9)
    )
    return payload, types.Updates(updates=items, users=(), chats=(), date=123, seq=9)


@pytest.mark.parametrize("buffer_type", [bytes, memoryview])
def test_generated_updates_decode_many_small_integer_vectors(
    backend: ModuleType, buffer_type: Callable[[bytes], bytes | memoryview]
) -> None:
    payload, expected = _updates_payload()

    assert types.Updates.deserialize(buffer_type(payload)) == expected


def test_gzip_rpc_result_bytes_decode_many_small_integer_vectors(backend: ModuleType) -> None:
    payload, expected = _updates_payload()

    assert decode_result_payload(GzipPacked(gzip.compress(payload))) == expected


@pytest.mark.parametrize("buffer_type", [bytes, memoryview])
def test_generated_photo_keeps_progressive_size_vectors(
    backend: ModuleType, buffer_type: Callable[[bytes], bytes | memoryview]
) -> None:
    sizes = (
        types.PhotoSizeProgressive(type="a", w=13, h=29, sizes=()),
        types.PhotoSizeProgressive(type="b", w=61, h=37, sizes=(17, 31, 101)),
    ) * 16
    wire_sizes = (
        struct.pack("<I", 0xFA3EFB95) + b"\x01a\x00\x00" + struct.pack("<ii", 13, 29) + _vector(()),
        struct.pack("<I", 0xFA3EFB95) + b"\x01b\x00\x00" + struct.pack("<ii", 61, 37) + _vector((17, 31, 101)),
    ) * 16
    payload = (
        struct.pack("<IIqq", 0xFB197A65, 1, 2**40 + 3, -7)
        + b"\x02xy\x00"
        + struct.pack("<iIi", 123, VECTOR_ID, len(sizes))
        + b"".join(wire_sizes)
        + struct.pack("<i", 4)
    )
    expected = types.Photo(
        has_stickers=True, id=2**40 + 3, access_hash=-7, file_reference=b"xy", date=123, sizes=sizes, dc_id=4
    )

    assert types.Photo.deserialize(buffer_type(payload)) == expected


def test_config_simple_wire_uses_bare_vectors_with_boxed_items() -> None:
    rule = types.AccessPointRule(phone_prefix_rules="1", dc_id=2, ips=(types.IpPort(ipv4=3, port=443),))
    config = types.HelpConfigSimple(date=4, expires=5, rules=(rule,))
    expected = (
        struct.pack("<IiiiI", 0x5A592A6C, 4, 5, 1, 0x4679B65F)
        + b"\x011\x00\x00"
        + struct.pack("<iiIii", 2, 1, 0xD433AD73, 3, 443)
    )
    assert config.serialize() == expected
    assert decode_object(expected, expected_type="help.ConfigSimple") == (config, len(expected))


def test_decode_object_consumes_typed_vector_and_rejects_other_result_types() -> None:
    data = b"abc" + _vector((17, -2)) + b"tail"
    assert decode_object(data, 3, "Vector<int>") == ((17, -2), len(data) - 4)
    with pytest.raises(TLCodecError, match="expected Peer"):
        decode_object(types.InputPeerSelf().serialize(), expected_type="Peer")


def test_generic_flag_bit_31_sets_the_unsigned_high_bit() -> None:
    @dataclass
    class HighFlag(TLConstructor):
        value: int | None
        CONSTRUCTOR_ID = 0x12345678
        QUALNAME = "highFlag"
        RESULT_TYPE = "HighFlag"
        TL_FIELDS = (TLField("value", "value", "int", flag="flags", flag_index=31, is_optional=True),)
        TL_FLAG_GROUPS = (TLFlagGroup("flags", "flags", 0),)

    expected = bytes.fromhex("78563412 00000080 07000000")
    assert HighFlag(7).serialize() == expected
    assert HighFlag.deserialize(expected) == HighFlag(7)
    assert HighFlag(None).serialize() == bytes.fromhex("78563412 00000000")


@pytest.mark.parametrize("size", [0, 1, 2, 3, 252, 253, 254, 255, 256, 257, 65_536])
def test_tl_bytes_and_strings_use_canonical_length_and_zero_padding(backend: ModuleType, size: int) -> None:
    payload = b"x" * size
    header = bytes([size]) if size <= 253 else b"\xfe" + size.to_bytes(3, "little")
    wire = header + payload + bytes(-(len(header) + size) % 4)
    assert backend.tl_encode_bytes(payload) == wire
    assert backend.tl_encode_string(payload.decode()) == wire
    data = b"pre" + wire + b"tail"
    assert backend.tl_decode_bytes(data, 3) == (payload, 3 + len(wire))
    assert backend.tl_decode_string(data, 3) == (payload.decode(), 3 + len(wire))


@pytest.mark.parametrize(
    "wire",
    [
        b"\xfe\x00\x00\x00",
        b"\xfe\x01\x00\x00x\x00\x00\x00",
        b"\xfe\xfd\x00\x00" + b"x" * 253 + bytes(3),
        b"\x00\x00\x01\x00",
        b"\x01x\xff\x00",
        b"\x02xy\x01",
        b"\xfe\xfe\x00\x00" + b"x" * 254 + b"\x00\x01",
    ],
)
def test_tl_bytes_and_strings_reject_overlong_length_and_nonzero_padding(backend: ModuleType, wire: bytes) -> None:
    for decoder in (backend.tl_decode_bytes, backend.tl_decode_string):
        with pytest.raises(ValueError):
            decoder(b"pre" + wire + b"tail", 3)


def test_tl_string_requires_utf8_while_bytes_preserve_arbitrary_payloads(backend: ModuleType) -> None:
    payload = b"\x80\xff"
    wire = b"\x02\x80\xff\x00"
    assert backend.tl_encode_bytes(payload) == wire
    assert backend.tl_decode_bytes(wire, 0) == (payload, 4)
    with pytest.raises(ValueError):
        backend.tl_decode_string(wire, 0)


@pytest.mark.parametrize("view_format", ["b", "c", "I"])
def test_bytes_length_and_offsets_are_unsigned_bytes_for_different_view_formats(
    view_format: Literal["b", "c", "I"],
) -> None:
    wire = b"head" + b"\xfe\x00\x01\x00" + b"x" * 256 + b"tail"
    view = memoryview(wire).cast(view_format)
    assert tl_codec.decode_bytes(view, 4) == (b"x" * 256, len(wire) - 4)
    assert tl_codec.decode_string(view, 4) == ("x" * 256, len(wire) - 4)


def test_strided_signed_memoryview_uses_the_logical_byte_order() -> None:
    wire = bytes.fromhex("fffe ff00 ff01 ff00") + b"\xffx" * 256
    data = memoryview(wire).cast("b")[1::2]
    assert tl_codec.decode_bytes(data) == (b"x" * 256, 260)


@pytest.mark.parametrize("value", [0, 2**31 - 1, 2**31, 2**32 - 1])
def test_tl_hash_words_are_unsigned_even_with_the_high_bit_set(value: int) -> None:
    wire = value.to_bytes(4, "little")
    assert tl_codec.encode_value("#", value) == wire
    assert decode_value("#", wire, 0) == (value, 4)
    assert encode_vector((value,), "#") == _vector_header(1) + wire
    assert decode_vector(_vector_header(1) + wire, 0, "#") == ((value,), 12)


@pytest.mark.parametrize("value", [-1, 2**32])
def test_tl_hash_words_reject_values_outside_the_unsigned_range(value: int) -> None:
    with pytest.raises(struct.error):
        tl_codec.encode_value("#", value)
    with pytest.raises(struct.error):
        encode_vector((value,), "#")


@pytest.mark.parametrize(
    ("name", "value", "wire"),
    [
        ("Int", -2, "da9b50a8 feffffff"),
        ("Long", 0x0102030405060708, "ba6c0722 0807060504030201"),
        ("Double", 1.5, "54c11022 000000000000f83f"),
        ("String", "é", "246e28b5 02c3a900"),
    ],
)
def test_boxed_primitive_constructor_matches_telegram_pseudodeclarations(name: str, value: object, wire: str) -> None:
    expected = bytes.fromhex(wire)
    assert tl_codec.encode_value(name, value) == expected
    assert decode_object(expected) == (value, len(expected))
    assert decode_object(expected, expected_type="Object") == (value, len(expected))
    assert decode_value(name, b"pre" + expected + b"tail", 3) == (value, 3 + len(expected))
    assert tl_codec.encode_value(f"%{name}", value) == expected[4:]
    assert decode_value(f"%{name}", expected, 4) == (value, len(expected))
    with pytest.raises(TLCodecError, match="expected Peer"):
        decode_value("Peer", expected, 0)


@pytest.mark.parametrize("expression", ["dataJSON", "%dataJSON", "%DataJSON", "(%DataJSON)"])
def test_bare_constructor_and_unique_boxed_alias_use_no_constructor(expression: str) -> None:
    value = types.DataJSON(data="{}")
    expected = b"\x02{}\x00"
    assert tl_codec.encode_value(expression, value) == expected
    assert decode_object(b"pre" + expected + b"tail", 3, expression) == (value, 7)
    assert decode_value(expression, memoryview(expected), 0) == (value, 4)
    with pytest.raises(TLCodecError):
        tl_codec.encode_value(expression, types.InputPeerSelf())


@pytest.mark.parametrize("expression", ["%InputPeer", "%Bool", "%missing"])
def test_bare_result_needs_an_unambiguous_constructor(expression: str) -> None:
    with pytest.raises(TLCodecError):
        tl_codec.encode_value(expression, types.InputPeerSelf())
    with pytest.raises(TLCodecError):
        decode_value(expression, b"", 0)


@pytest.mark.parametrize("expression", ["%Vector<%DataJSON>", "%(Vector %DataJSON)", "(vector dataJSON)"])
def test_bare_vectors_of_bare_items_preserve_count_and_exact_offset(expression: str) -> None:
    values = (types.DataJSON(data="{}"), types.DataJSON(data="[]"))
    expected = b"\x02\x00\x00\x00\x02{}\x00\x02[]\x00"
    assert tl_codec.encode_value(expression, values) == expected
    assert decode_value(expression, b"x" + expected + b"suffix", 1) == (values, 1 + len(expected))


@pytest.mark.parametrize("expression", ["%True", "%(True)", "inputPeerSelf", "%inputPeerSelf", "storage.fileUnknown"])
def test_vectors_of_zero_width_bare_constructors_reject_counts_before_iteration(expression: str) -> None:
    with pytest.raises(TLCodecError, match="zero-width"):
        decode_vector(_vector_header(2**31 - 1), 0, expression)
    with pytest.raises(TLCodecError, match="zero-width"):
        encode_vector((), expression)
    with pytest.raises(TLCodecError, match="zero-width"):
        decode_vector(_vector_header(0), 0, f"Vector<{expression}>")


@pytest.mark.parametrize("expression", ["true", "inputPeerSelf", "inputTakeoutFileLocation"])
def test_bare_empty_values_consume_no_bytes_and_validate_their_offset(expression: str) -> None:
    value, offset = decode_value(expression, b"x", 1)
    assert offset == 1
    assert tl_codec.encode_value(expression, value) == b""
    for outside in (-1, 2):
        with pytest.raises(TLCodecError):
            decode_value(expression, b"x", outside)


def test_parenthesized_vector_arguments_keep_each_level_of_boxing() -> None:
    values = ((1, 2), ())
    expected = _vector_header(2) + struct.pack("<iiii", 2, 1, 2, 0)
    assert tl_codec.encode_value("(Vector (vector int))", values) == expected
    assert decode_value("(Vector (vector int))", expected, 0) == (values, len(expected))


def test_untyped_vector_requires_explicit_element_type() -> None:
    with pytest.raises(TLCodecError, match="encode_vector"):
        types.Vector().serialize()
    for payload in (_vector_header(0)[:4], _vector_header(0), _vector((1, 2))):
        with pytest.raises(TLCodecError, match="decode_vector"):
            types.Vector.deserialize(payload)
        with pytest.raises(TLCodecError, match="decode_vector"):
            decode_object(payload)
    assert decode_object(_vector((1, 2)), expected_type="Vector<int>") == ((1, 2), 16)


@pytest.mark.parametrize("item_type", ["long", "int"])
@pytest.mark.parametrize("value", [1.75, "1"])
def test_integer_vectors_do_not_silently_truncate_or_parse_elements(
    backend: ModuleType, item_type: str, value: object
) -> None:
    with pytest.raises((TypeError, struct.error)):
        encode_vector((value,), item_type)


def test_generic_vector_checks_count_before_materializing_impossible_items(monkeypatch: pytest.MonkeyPatch) -> None:
    def forbidden_decode(*args: object) -> None:
        pytest.fail("an impossible count must fail before decoding the first item")

    monkeypatch.setattr(tl_codec, "decode_value", forbidden_decode)
    with pytest.raises(TLCodecError, match="vector count exceeds remaining payload"):
        decode_vector(_vector_header(2) + types.InputPeerSelf().serialize(), 0, "InputPeer")


def test_generated_shared_flags_require_complete_groups_and_preserve_falsy_payloads() -> None:
    peer = types.InputPeerSelf()
    for request in (
        functions.MessagesTranslateText(peer=peer, to_lang="en"),
        functions.MessagesTranslateText(id=(), to_lang="en"),
        functions.MessagesRequestUrlAuth(peer=peer, msg_id=0),
        functions.AccountInitTakeoutSession(files=True),
        types.User(id=1, bot=True),
    ):
        with pytest.raises(TLCodecError):
            request.serialize()

    translated = functions.MessagesTranslateText(peer=peer, id=(), to_lang="en")
    assert type(translated).deserialize(translated.serialize()) == translated
    session = functions.AccountInitTakeoutSession(files=True, file_max_size=0)
    assert type(session).deserialize(session.serialize()) == session
    assert functions.AccountInitTakeoutSession(file_max_size=0).serialize() == session.serialize()


def test_generic_shared_flags_require_every_payload_when_a_flag_is_set() -> None:
    @dataclass
    class SharedFlag(TLConstructor):
        present: bool = False
        x: int | None = None
        y: int | None = None
        CONSTRUCTOR_ID = 0x12345678
        QUALNAME = "sharedFlag"
        RESULT_TYPE = "SharedFlag"
        TL_FIELDS = (
            TLField("present", "present", "true", flag="bits", flag_index=2, is_optional=True, is_true_flag=True),
            TLField("x", "x", "int", flag="bits", flag_index=2, is_optional=True),
            TLField("y", "y", "int", flag="bits", flag_index=2, is_optional=True),
        )
        TL_FLAG_GROUPS = (TLFlagGroup("bits", "bits", 0),)

    for incomplete in (SharedFlag(True), SharedFlag(x=1), SharedFlag(y=2)):
        with pytest.raises(TLCodecError, match=r"bits\.2"):
            incomplete.serialize()
    assert SharedFlag().serialize() == bytes.fromhex("78563412 00000000")
    expected = bytes.fromhex("78563412 04000000 00000000 02000000")
    assert SharedFlag(x=0, y=2).serialize() == expected
    assert SharedFlag.deserialize(expected) == SharedFlag(True, 0, 2)


def test_generic_request_wrappers_are_typed_and_infer_the_query_without_serializing_its_type() -> None:
    inner = functions.HelpGetConfig()
    wrapper = functions.InvokeWithoutUpdates(query=inner)
    expected = struct.pack("<II", wrapper.CONSTRUCTOR_ID, inner.CONSTRUCTOR_ID)
    assert wrapper.serialize() == expected
    assert decode_value("!X", expected, 0) == (wrapper, len(expected))
    assert functions.InvokeWithoutUpdates.deserialize(expected) == wrapper
    assert decode_object(expected) == (wrapper, len(expected))
    for value in (types.InputPeerSelf(), types.BoolFalse()):
        with pytest.raises(TLCodecError):
            functions.InvokeWithoutUpdates(query=value).serialize()
        with pytest.raises(TLCodecError):
            functions.InvokeWithoutUpdates.deserialize(expected[:4] + value.serialize())
    for expected_type in ("Config", "Object", "X"):
        with pytest.raises(TLCodecError):
            tl_codec.encode_value(expected_type, inner)
        with pytest.raises(TLCodecError):
            decode_value(expected_type, inner.serialize(), 0)


def test_generated_payload_validates_nested_types_before_writing_them() -> None:
    with pytest.raises(TLCodecError, match="expected InputPeer"):
        types.InputPeerUserFromMessage(peer=types.PeerUser(user_id=1), msg_id=2, user_id=3).serialize()
    with pytest.raises(TLCodecError, match="expected InputPeer"):
        encode_vector((types.PeerUser(user_id=1),), "InputPeer")
    with pytest.raises(TLCodecError, match=r"expected storage\.FileType"):
        types.UploadFile(type=types.InputPeerSelf(), mtime=0, bytes=b"").serialize()
    with pytest.raises(TLCodecError, match="expected Bool"):
        tl_codec.encode_value("Bool", types.BoolFalse())
    with pytest.raises(TLCodecError, match="true"):
        tl_codec.encode_value("true", False)


@pytest.mark.parametrize("kind", [None, "InputPeer", "Bool", "Vector<int>", "Vector<long>", "Vector<string>"])
def test_unknown_constructor_distinguishes_layer_misses_from_wrong_known_types(
    backend: ModuleType, kind: str | None
) -> None:
    wire_id = 0xDEADBEEF
    with pytest.raises(UnknownConstructorError) as error:
        decode_object(b"pre" + struct.pack("<II", wire_id, 0), 3, kind)
    assert error.value.constructor_id == wire_id
    if kind is not None:
        with pytest.raises(ValueError) as known:
            decode_object(types.PeerUser(user_id=1).serialize(), expected_type=kind)
        assert not isinstance(known.value, UnknownConstructorError)
    with pytest.raises(ValueError) as truncated:
        decode_object(b"\xef\xbe", expected_type=kind)
    assert not isinstance(truncated.value, UnknownConstructorError)


@pytest.mark.parametrize("as_memoryview", [False, True])
def test_unknown_constructor_in_generated_field_preserves_wire_identifier(as_memoryview: bool) -> None:
    wire_id = 0xDEADBEEF
    wire = struct.pack("<IIi", types.UploadFile.CONSTRUCTOR_ID, wire_id, 0) + bytes(4)
    with pytest.raises(UnknownConstructorError) as error:
        types.UploadFile.deserialize(memoryview(wire) if as_memoryview else wire)
    assert error.value.constructor_id == wire_id


@pytest.mark.parametrize("cls", [types.InputPeerSelf, functions.UploadSaveFilePart])
def test_generated_class_mismatch_distinguishes_unknown_constructor(cls: type[TLObject]) -> None:
    wire_id = 0xDEADBEEF
    with pytest.raises(UnknownConstructorError) as error:
        cls.deserialize(struct.pack("<I", wire_id))
    assert error.value.constructor_id == wire_id
    with pytest.raises(TLCodecError) as mismatch:
        cls.deserialize(types.InputPeerEmpty().serialize())
    assert not isinstance(mismatch.value, UnknownConstructorError)


@dataclass(slots=True)
class _WireSample:
    value: Any
    wire: bytes
    shared_payloads: tuple[str, ...] = ()


def _schema_sample(row: dict[str, Any], samples: dict[str, _WireSample], *, full: bool) -> _WireSample:
    """Assemble a wire oracle directly from JSON field order, independent of the generated serializers."""
    cls = types.NAME_MAP[row["predicate"]] if "predicate" in row else functions.NAME_MAP[row["method"]]
    names = {field.name: field.python_name for field in cls.TL_FIELDS}
    flags: dict[str, int] = defaultdict(int)
    groups: dict[str, list[tuple[str, str]]] = defaultdict(list)
    if full:
        for param in row["params"]:
            marker, conditional, inner = param["type"].partition("?")
            if conditional:
                word, bit = marker.split(".")
                flags[word] |= 1 << int(bit)
                groups[marker].append((names[param["name"]], inner))
    values = {}
    wire = bytearray(struct.pack("<I", int(row["id"]) & 0xFFFFFFFF))
    for param in row["params"]:
        name, kind = param["name"], param["type"]
        if kind == "#":
            wire.extend(struct.pack("<I", flags[name]))
            continue
        if "?" in kind:
            if not full:
                continue
            kind = kind.split("?")[1]
        if kind.startswith(("Vector<", "vector<")):
            if kind.startswith("V"):
                wire.extend(samples["vector"].wire)
            wire.extend(struct.pack("<i", int(full)))
            if full:
                element = samples[kind[7:-1]]
                values[names[name]] = (element.value,)
                wire.extend(element.wire)
            else:
                values[names[name]] = ()
        else:
            field = samples[kind]
            values[names[name]] = field.value
            wire.extend(field.wire)
    shared = tuple(name for group in groups.values() if len(group) > 1 for name, kind in group if kind != "true")
    return _WireSample(cls(**values), bytes(wire), shared)


@pytest.fixture(scope="module")
def _schema_samples() -> tuple[_WireSample, ...]:
    """Resolve small, finite nested values before exercising each declaration with absent and present options."""
    schema = json.loads((Path(__file__).parents[1] / "tools/schema/schema.json").read_text(encoding="utf-8"))
    constructors = schema["constructors"]
    methods = schema["methods"]
    ids = {row.get("predicate") or row["method"]: int(row["id"]) & 0xFFFFFFFF for row in constructors + methods}
    samples = {
        "true": _WireSample(True, b""),
        "Bool": _WireSample(False, struct.pack("<I", ids["boolFalse"])),
        "vector": _WireSample(None, struct.pack("<I", ids["vector"])),
        "!X": _WireSample(functions.HelpGetConfig(), struct.pack("<I", ids["help.getConfig"])),
        "int": _WireSample(-37, struct.pack("<i", -37)),
        "long": _WireSample(-(1 << 47), struct.pack("<q", -(1 << 47))),
        "int128": _WireSample(2**127 + 3, (2**127 + 3).to_bytes(16, "little")),
        "int256": _WireSample(2**255 + 3, (2**255 + 3).to_bytes(32, "little")),
        "double": _WireSample(3.125, struct.pack("<d", 3.125)),
        "string": _WireSample("é", bytes.fromhex("02c3a900")),
        "bytes": _WireSample(bytes(range(256)), bytes.fromhex("fe000100") + bytes(range(256))),
    }
    concrete = [row for row in constructors if row["predicate"] != "vector"]
    ordered = sorted(concrete, key=lambda row: len(row["params"]))
    previous = 0
    while previous != len(samples):
        previous = len(samples)
        for row in ordered:
            if row["type"] in samples:
                continue
            required = (p["type"] for p in row["params"] if "?" not in p["type"] and p["type"] != "#")
            if all(kind in samples or kind.startswith(("Vector<", "vector<")) for kind in required):
                samples[row["type"]] = _schema_sample(row, samples, full=False)
    return tuple(_schema_sample(row, samples, full=full) for row in concrete + methods for full in (False, True))


def test_pinned_schema_wire_roundtrips_and_rejects_partial_flag_groups(
    backend: ModuleType, _schema_samples: tuple[_WireSample, ...], monkeypatch: pytest.MonkeyPatch
) -> None:
    if backend is fallback:
        monkeypatch.setattr(fast, "_native_encode", None)
        monkeypatch.setattr(fast, "_native_decode", None)
    for sample in _schema_samples:
        value, wire = sample.value, sample.wire
        cls = type(value)
        assert value.serialize() == wire, cls.QUALNAME
        assert serialize_object(value, boxed=False) == wire[4:], cls.QUALNAME
        assert cls.deserialize(wire) == value, cls.QUALNAME
        data = b"pre" + wire + b"tail"
        assert deserialize_object(cls, memoryview(data), 3) == (value, 3 + len(wire)), cls.QUALNAME
        # Prefix aliases share their ID with a complete RPC wrapper and require explicit class dispatch
        if functions.CONSTRUCTOR_ID_MAP.get(cls.CONSTRUCTOR_ID, cls) is cls:
            expected = (
                (cls.QUALNAME == "boolTrue")
                if cls.RESULT_TYPE == "Bool" and isinstance(value, TLConstructor)
                else value
            )
            assert decode_object(data, 3) == (expected, 3 + len(wire)), cls.QUALNAME
        for field in sample.shared_payloads:
            with pytest.raises(TLCodecError):
                replace(value, **{field: None}).serialize()


def test_outgoing_reference_replacement_preserves_every_other_wire_field(
    _schema_samples: tuple[_WireSample, ...],
) -> None:
    """Build acyclic ancestor paths bottom-up from the pinned schema, independently of the generated walk."""
    from miniproto.media._reference_requests import _ReferencePath

    parents: dict[str, list[tuple[Any, TLField]]] = defaultdict(list)
    minimal = {type(sample.value): sample.value for sample in _schema_samples[::2]}
    for cls, value in minimal.items():
        if isinstance(value, TLRequest) or cls.QUALNAME.startswith("input"):
            for field in cls.TL_FIELDS:
                parents[field.vector_item_type or field.type].append((value, field))

    def requests(child: Any, seen: frozenset[type]) -> Iterator[Any]:
        for parent, field in parents[type(child).RESULT_TYPE]:
            if type(parent) in seen:
                continue
            wrapped = replace(parent, **{field.python_name: (child,) if field.is_vector else child})
            if isinstance(wrapped, TLRequest):
                yield wrapped
            else:
                yield from requests(wrapped, seen | {type(parent)})

    for cls in (types.InputDocument, types.InputPhoto, types.InputDocumentFileLocation, types.InputPhotoFileLocation):
        original = replace(minimal[cls], id=42, access_hash=-71, file_reference=b"old-reference")
        renewed = replace(original, file_reference=b"new-reference")
        exercised = False
        for request in requests(original, frozenset({cls})):
            path = _ReferencePath()
            assert path.locate(request, None) is original, type(request)
            before = request.serialize()
            updated = path.rebuild(renewed)
            assert isinstance(updated, TLRequest)
            assert updated.serialize() == before.replace(b"old-reference", b"new-reference") != before
            assert request.serialize() == before
            exercised = True
        assert exercised, cls
