"""MTProto service wire formats, envelope lengths and message clock behavior."""

from __future__ import annotations

from struct import pack
from types import SimpleNamespace

import pytest

from miniproto import _native_fallback
from miniproto.crypto import native
from miniproto.errors import ProtocolValidationError
from miniproto.mtproto import (
    DestroyAuthKey,
    DestroyAuthKeyResult,
    DestroySession,
    FutureSalt,
    FutureSalts,
    GetFutureSalts,
    HttpWait,
    MessageContainer,
    MessageContainerItem,
    MessageCopy,
    MsgResendReq,
    MsgsAck,
    MsgsAllInfo,
    MsgsStateInfo,
    MsgsStateReq,
    MTProtoState,
    Pong,
    RpcAnswerDropped,
    RpcAnswerDroppedRunning,
    RpcAnswerUnknown,
    RpcDropAnswer,
    RpcResult,
    decode_encrypted_message,
    decode_message_body,
    decode_unencrypted_message,
    encode_encrypted_message,
    encode_get_future_salts,
    encode_message_body,
    encode_unencrypted_message,
)
from miniproto.mtproto import state as state_module
from miniproto.tl import encode_bytes, fast

_SESSION_ID = 0xFFAABBCC11223344
_KEY = bytes(range(256))


@pytest.fixture(params=("python", "rust"))
def service_backend(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> None:
    if request.param == "python":
        monkeypatch.setattr(native, "_native_impl", _native_fallback)
        monkeypatch.setattr(fast, "_native_decode", None)
        monkeypatch.setattr(fast, "_native_encode", None)
    elif not fast.native_fast_paths_available():
        pytest.skip("native TL fast paths are unavailable")


@pytest.mark.usefixtures("service_backend")
@pytest.mark.parametrize(
    ("body", "wire"),
    [
        (GetFutureSalts(64), pack("<Ii", 0xB921BD04, 64)),
        (FutureSalt(1, 21, _SESSION_ID), pack("<IiiQ", 0x0949D9DC, 1, 21, _SESSION_ID)),
        (
            FutureSalts(4, 17, (FutureSalt(1, 21, _SESSION_ID),)),
            pack("<IqiiiiQ", 0xAE500895, 4, 17, 1, 1, 21, _SESSION_ID),
        ),
        (DestroySession(_SESSION_ID), pack("<IQ", 0xE7512126, _SESSION_ID)),
        (DestroyAuthKey(), pack("<I", 0xD1435160)),
        (DestroyAuthKeyResult("ok"), pack("<I", 0xF660E1D4)),
        (DestroyAuthKeyResult("none"), pack("<I", 0x0A9F2259)),
        (DestroyAuthKeyResult("fail"), pack("<I", 0xEA109B13)),
        (HttpWait(25, 50, 25000), pack("<Iiii", 0x9299359F, 25, 50, 25000)),
        (RpcDropAnswer(4), pack("<Iq", 0x58E4A740, 4)),
        (RpcAnswerUnknown(), pack("<I", 0x5E2AD36E)),
        (RpcAnswerDroppedRunning(), pack("<I", 0xCD78E586)),
        (RpcAnswerDropped(5, 3, 32), pack("<Iqii", 0xA43AD8B7, 5, 3, 32)),
        (Pong(-5, 17), pack("<Iqq", 0x347773C5, -5, 17)),
        (("ping", -5), pack("<Iq", 0x7ABE77EC, -5)),
        (("ping_delay_disconnect", -5, 75), pack("<Iqi", 0xF3427B8C, -5, 75)),
    ],
)
def test_service_fields_match_the_mtproto_schema(body: object, wire: bytes) -> None:
    assert encode_message_body(body) == wire
    assert decode_message_body(wire) == body
    assert decode_message_body(memoryview(wire)) == body
    with pytest.raises(ValueError):
        decode_message_body(wire[:-1])
    with pytest.raises(ValueError, match="trailing"):
        decode_message_body(wire + bytes(4))


@pytest.mark.usefixtures("service_backend")
def test_message_copy_boxes_the_original_while_a_simple_container_uses_bare_messages() -> None:
    item = MessageContainerItem(65, 1, b"data")
    bare = pack("<qii", 65, 1, 4) + b"data"
    boxed = pack("<I", 0x5BB8E511) + bare
    copy = pack("<I", 0xE06046B2) + boxed
    container = pack("<Ii", 0x73F1F8DC, 1) + bare
    assert encode_message_body(item) == boxed
    assert encode_message_body(MessageCopy(item)) == copy
    assert encode_message_body(MessageContainer((item,))) == container
    assert decode_message_body(container) == MessageContainer((item,))
    decoded = decode_message_body(copy)
    assert isinstance(decoded, MessageCopy)
    assert decoded.orig_message == item
    assert isinstance(decoded.orig_message.body, memoryview)
    assert decoded.orig_message.body.obj is copy
    with pytest.raises(ValueError, match="boxed"):
        decode_message_body(copy[:4] + bare)
    with pytest.raises(ValueError, match="trailing"):
        decode_message_body(copy + bytes(4))


@pytest.mark.usefixtures("service_backend")
@pytest.mark.parametrize(("size", "padding_size"), [(0, 16), (4, 12), (12, 20), (4096, 16), (524288, 1024)])
@pytest.mark.parametrize("client_to_server", [False, True])
def test_authenticated_envelope_preserves_body_padding_and_receipt_across_buffers(
    size: int, padding_size: int, client_to_server: bool
) -> None:
    msg_id = 0x1122334455667788 if client_to_server else 0x1122334455667789
    body = (bytes(range(256)) * (size // 256 + 1))[:size]
    padding = bytes(index % 251 for index in range(padding_size))
    expected = _native_fallback.mtproto_encode_message_with_ack(
        _KEY, 0xFFFFFFFFFFFFFFFF, _SESSION_ID, msg_id, 3, body, client_to_server, padding
    )
    packet, token = native.mtproto_encode_message_with_ack(
        _KEY,
        0xFFFFFFFFFFFFFFFF,
        _SESSION_ID,
        msg_id,
        3,
        memoryview(body),
        client_to_server=client_to_server,
        padding=padding,
    )
    assert (packet, token) == expected
    assert isinstance(packet, bytes)
    source = bytearray(b"pre" + packet + b"post")
    wire = memoryview(source)[3:-4]
    fields = native.mtproto_decode_message(_KEY, wire, client_to_server=client_to_server)
    decoded = decode_encrypted_message(_KEY, wire, client_to_server=client_to_server)
    source[3:-4] = bytes(len(packet))
    assert fields == (packet[:8], 0xFFFFFFFFFFFFFFFF, _SESSION_ID, msg_id, 3, body, padding)
    assert all(isinstance(value, bytes) for value in (fields[0], fields[5], fields[6]))
    assert isinstance(decoded.body, memoryview) and decoded.body.readonly and decoded.body == body
    assert isinstance(decoded.padding, memoryview) and decoded.padding.readonly and decoded.padding == padding
    assert (decoded.auth_key_id, decoded.server_salt, decoded.session_id, decoded.msg_id, decoded.seq_no) == fields[:5]


@pytest.mark.usefixtures("service_backend")
def test_authenticated_envelope_snapshots_strided_views_and_rejects_corruption() -> None:
    body = bytes(range(256)) * 17
    packet = encode_encrypted_message(_KEY, 1, _SESSION_ID, 9, 3, body, client_to_server=False)
    interleaved = bytearray(2 * len(packet))
    interleaved[::2] = packet
    wire = memoryview(interleaved)[::2]
    assert decode_encrypted_message(_KEY, wire).body == body
    for index in (0, 8, 24, len(packet) - 1):
        wire[index] ^= 1
        with pytest.raises(ValueError, match="msg_key verification failed"):
            decode_encrypted_message(_KEY, wire)
        wire[index] ^= 1
    for invalid in (wire[:23], wire[:24], wire[:-1]):
        with pytest.raises(ValueError, match="msg_key verification failed"):
            decode_encrypted_message(_KEY, invalid)


def test_envelope_decoder_supports_backends_with_separate_body_and_padding_only(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    packet = _native_fallback.mtproto_encode_message(_KEY, 1, _SESSION_ID, 9, 3, b"data", False, b"p" * 12)
    backend = SimpleNamespace(mtproto_decode_message=_native_fallback.mtproto_decode_message)
    monkeypatch.setattr(native, "_native_impl", backend)
    message = decode_encrypted_message(_KEY, memoryview(packet))
    assert message.body == b"data" and message.padding == b"p" * 12


@pytest.mark.usefixtures("service_backend")
def test_rpc_result_preserves_the_original_body_view_and_rejects_a_truncated_request_id() -> None:
    prefix = pack("<Iq", 0xF35C6D01, -17)
    for payload in (b"", b"data", bytes(524288)):
        wire = prefix + payload
        result = decode_message_body(memoryview(wire))
        assert isinstance(result, RpcResult) and result.req_msg_id == -17
        assert isinstance(result.result, memoryview) and result.result.obj is wire
        assert result.result == payload
        assert encode_message_body(result) == wire
    assert encode_message_body(RpcResult(-17, memoryview(b"a.b.c.d.")[::2])) == prefix + b"abcd"
    for length in range(len(prefix)):
        with pytest.raises(ValueError):
            decode_message_body(prefix[:length])


@pytest.mark.usefixtures("service_backend")
@pytest.mark.parametrize(("client_to_server", "msg_id"), [(True, 5), (True, 6), (True, 7), (False, 4), (False, 6)])
def test_authenticated_envelope_checks_message_id_direction(client_to_server: bool, msg_id: int) -> None:
    packet = native.mtproto_encode_message(_KEY, 1, _SESSION_ID, msg_id, 0, b"data", client_to_server=client_to_server)
    with pytest.raises(ProtocolValidationError, match="msg_id_parity"):
        decode_encrypted_message(_KEY, packet, client_to_server=client_to_server)


@pytest.mark.usefixtures("service_backend")
def test_authenticated_client_envelope_requires_a_timestamp_fraction() -> None:
    packet = native.mtproto_encode_message(_KEY, 1, _SESSION_ID, 1000 << 32, 0, b"data", client_to_server=True)
    with pytest.raises(ProtocolValidationError, match="msg_id_fraction"):
        decode_encrypted_message(_KEY, packet, client_to_server=True)


@pytest.mark.usefixtures("service_backend")
@pytest.mark.parametrize("seq_no", [-1, -(2**31)])
def test_negative_sequence_numbers_fail_in_authenticated_envelopes_containers_and_copies(seq_no: int) -> None:
    item = MessageContainerItem(65, seq_no, b"data")
    bare = pack("<qii", 65, seq_no, 4) + b"data"
    for wrapper, header in (
        (MessageContainer((item,)), pack("<Ii", 0x73F1F8DC, 1)),
        (MessageCopy(item), pack("<II", 0xE06046B2, 0x5BB8E511)),
    ):
        with pytest.raises(ValueError, match="sequence number"):
            encode_message_body(wrapper)
        with pytest.raises(ValueError, match="sequence number"):
            decode_message_body(header + bare)
    with pytest.raises(ValueError, match="sequence number"):
        encode_encrypted_message(_KEY, 1, _SESSION_ID, 4, seq_no, b"data")
    plaintext = pack("<QQ", 1, _SESSION_ID) + bare + bytes(12)
    packet = b"".join(native.mtproto_encrypt_payload(_KEY, plaintext, client_to_server=False))
    with pytest.raises(ValueError, match="sequence number"):
        decode_encrypted_message(_KEY, packet)
    with pytest.raises(ValueError, match="msg_key verification failed"):
        decode_encrypted_message(_KEY, bytes(8) + packet[8:])


@pytest.mark.usefixtures("service_backend")
@pytest.mark.parametrize("size", [-4, 0, 1, 3, 5, 8])
def test_declared_container_item_size_must_fit_an_aligned_boxed_body(size: int) -> None:
    bare = pack("<qii", 65, 1, size) + b"data"[: max(size, 0)]
    for header in (pack("<Ii", 0x73F1F8DC, 1), pack("<II", 0xE06046B2, 0x5BB8E511)):
        with pytest.raises(ValueError):
            decode_message_body(header + bare)
    if 0 <= size <= 5:
        item = MessageContainerItem(65, 1, bytes(size))
        for wrapper in (MessageContainer((item,)), MessageCopy(item)):
            with pytest.raises(ValueError, match="item length"):
                encode_message_body(wrapper)


@pytest.mark.usefixtures("service_backend")
def test_container_boundary_allows_empty_and_1024_messages_and_rejects_larger_counts() -> None:
    items = tuple(MessageContainerItem(index * 4 + 1, 1, b"data") for index in range(1024))
    for valid in (MessageContainer(()), MessageContainer(items)):
        assert decode_message_body(encode_message_body(valid)) == valid
    with pytest.raises(ProtocolValidationError, match="container_message_limit"):
        encode_message_body(MessageContainer((*items, items[0])))
    with pytest.raises(ProtocolValidationError, match="container_message_limit"):
        decode_message_body(pack("<Ii", 0x73F1F8DC, 1025))


@pytest.mark.usefixtures("service_backend")
@pytest.mark.parametrize(
    ("count", "bulk_index"), [(63, None), (64, None), (128, 0), (128, 57), (128, 127), (1024, None)]
)
def test_container_encoding_preserves_mixed_body_sizes_and_message_order(count: int, bulk_index: int | None) -> None:
    fields = tuple(
        (
            (1000 << 32) + 4 * index + 1,
            2 * index + 1,
            bytes((index % 256,)) * (260 if index == bulk_index else 4 * (1 + index % 64)),
        )
        for index in range(count)
    )
    expected = pack("<Ii", 0x73F1F8DC, count) + b"".join(
        pack("<qii", msg_id, seq_no, len(body)) + body for msg_id, seq_no, body in fields
    )
    container = MessageContainer(tuple(MessageContainerItem(*values) for values in fields))
    assert encode_message_body(container) == expected
    assert decode_message_body(expected) == container


@pytest.mark.usefixtures("service_backend")
@pytest.mark.parametrize("service", [MsgsAck, MsgResendReq, MsgsStateReq])
def test_service_id_limits_apply_to_each_vector_before_loading_its_members(
    service: type[MsgsAck | MsgResendReq | MsgsStateReq],
) -> None:
    ids = tuple(range(8192))
    wire = encode_message_body(service(ids))
    assert decode_message_body(wire) == service(ids)
    assert decode_message_body(memoryview(wire)) == service(ids)
    with pytest.raises(ValueError, match="8192"):
        encode_message_body(service((*ids, 8192)))
    with pytest.raises(ValueError, match="8192"):
        decode_message_body(wire[:8] + pack("<i", 8193) + wire[12:] + bytes(8))


@pytest.mark.usefixtures("service_backend")
def test_status_messages_accept_all_flags_and_validate_every_status_byte() -> None:
    statuses = bytes(flags | status for flags in range(0, 256, 8) for status in (1, 2, 3, 4))
    ids = tuple(range(len(statuses)))
    for body in (MsgsStateInfo(1, statuses), MsgsAllInfo(ids, statuses), MsgsStateInfo(1, b"\x04" * 8192)):
        assert decode_message_body(encode_message_body(body)) == body
    for invalid in (0, 5, 6, 7, 8, 255):
        encoded = bytes([invalid])
        for body in (MsgsStateInfo(1, encoded), MsgsAllInfo((1,), encoded)):
            with pytest.raises(ValueError, match="status byte"):
                encode_message_body(body)
        for prefix in (pack("<Iq", 0x04DEB57D, 1), pack("<IIiq", 0x8CC0D131, 0x1CB5C415, 1, 1)):
            with pytest.raises(ValueError, match="status byte"):
                decode_message_body(prefix + encode_bytes(encoded))
    with pytest.raises(ValueError, match="one status byte"):
        decode_message_body(pack("<IIiq", 0x8CC0D131, 0x1CB5C415, 1, 1) + encode_bytes(b""))
    oversized = b"\x04" * 8193
    with pytest.raises(ValueError, match="8192"):
        decode_message_body(pack("<Iq", 0x04DEB57D, 1) + encode_bytes(oversized))
    with pytest.raises(ValueError, match="8192"):
        encode_message_body(MsgsStateInfo(1, oversized))


@pytest.mark.parametrize("count", [-1, 0, 65])
def test_future_salt_request_rejects_counts_outside_the_protocol_range(count: int) -> None:
    with pytest.raises(ValueError, match="1 and 64"):
        encode_get_future_salts(count)
    with pytest.raises(ValueError, match="1 and 64"):
        decode_message_body(pack("<Ii", 0xB921BD04, count))


def test_drop_answer_response_preserves_the_original_request_correlation() -> None:
    dropped = RpcAnswerDropped(49, 3, 32)
    encoded = encode_message_body(RpcResult(44, dropped))
    reply = decode_message_body(encoded)
    assert isinstance(reply, RpcResult)
    assert reply.req_msg_id == 44
    assert isinstance(reply.result, memoryview)
    assert decode_message_body(reply.result) == dropped


def test_plain_envelope_matches_the_published_req_pq_multi_example() -> None:
    # https://core.telegram.org/mtproto/samples-auth_key#1-client-sends-query-to-server
    packet = bytes.fromhex("0000000000000000 78f404006170466a 14000000 f18e7ebe 51a1143fc7a3666be4be54d6890a02dc")
    message = decode_unencrypted_message(packet)
    assert message.msg_id == 0x6A4670610004F478
    assert message.body == packet[20:]
    assert encode_unencrypted_message(message.msg_id, message.body) == packet


@pytest.mark.parametrize(("length", "body"), [(-4, b""), (3, b"bad"), (8, b"data"), (4, b"datajunk")])
def test_plain_envelope_requires_exact_aligned_body_length(length: int, body: bytes) -> None:
    packet = pack("<Qqi", 0, 1, length) + body
    with pytest.raises(ValueError, match="body length"):
        decode_unencrypted_message(packet)
    with pytest.raises(ValueError, match="divisible by 4"):
        encode_unencrypted_message(4, b"bad")


def test_message_clock_skips_zero_fraction_from_time_or_monotonic_increment(monkeypatch: pytest.MonkeyPatch) -> None:
    state = MTProtoState(_KEY)
    monkeypatch.setattr(MTProtoState, "_wall_time", lambda _self: 1000.0)
    assert state.next_msg_id() == (1000 << 32) + 4
    assert state.next_msg_id() == (1000 << 32) + 8
    state._last_msg_id = (1001 << 32) - 4
    assert state.next_msg_id() == (1001 << 32) + 4


def test_server_clock_checks_fractional_timestamps_at_both_skew_limits() -> None:
    state = MTProtoState(_KEY)
    first = (1000 << 32) + (1 << 31) + 1
    state.commit_incoming(first, now=1000.0)
    assert state.time_offset == pytest.approx(0.5)
    for offset in (-300, 30):
        assert state.validate_incoming(first + (offset << 32), session_id=state.session_id, now=1000.0)
    with pytest.raises(ProtocolValidationError, match="msg_id_future"):
        state.validate_incoming(first + (30 << 32) + (1 << 30), session_id=state.session_id, now=1000.0)
    with pytest.raises(ProtocolValidationError, match="msg_id_past"):
        state.validate_incoming(first - (300 << 32) - (1 << 30), session_id=state.session_id, now=1000.0)


def test_repeated_receipts_preserve_ack_deadline_and_state_replies_clear_only_sent_ids(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    state = MTProtoState(_KEY)
    monkeypatch.setattr(state_module.time, "monotonic", lambda: 10.0)
    state.commit_incoming(101)
    monkeypatch.setattr(state_module.time, "monotonic", lambda: 15.0)
    state.commit_incoming(105)
    state.queue_ack(101)
    assert state.oldest_pending_ack_age() == 5.0
    state.mark_acks_sent((101,), clear_pending=True)
    assert state.message_statuses((101, 105)) == bytes((12, 4))
    assert state.pop_pending_acks() == (105,)
