from __future__ import annotations

import asyncio
import itertools
import struct
import zlib
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from typing import cast

import pytest

from miniproto.config import TransportConfig, TransportMode
from miniproto.connection import framing as framing_module
from miniproto.connection.framing import (
    NativeFrameCodec,
    PayloadFrame,
    PythonFrameCodec,
    QuickAckFrame,
    TransportErrorFrame,
    create_frame_codec,
    native_transport_available,
)
from miniproto.connection.tcp_full import TcpFullTransport
from miniproto.connection.transport import (
    ConnectionEndpoint,
    StreamPair,
    TransportClosed,
    TransportError,
    TransportTimeout,
    default_stream_connector,
    open_transport,
)
from miniproto.errors import ProtocolValidationError, TransportFlood

PAYLOAD = bytes(range(40))
QUICK_ACK_TOKEN = 0x92345678
ALL_MODES = ("tcp_abridged", "tcp_intermediate", "tcp_padded_intermediate", "tcp_full")
type _CodecType = type[PythonFrameCodec] | type[NativeFrameCodec]


@pytest.fixture(
    params=[
        PythonFrameCodec,
        pytest.param(
            NativeFrameCodec,
            marks=pytest.mark.skipif(not native_transport_available(), reason="native extension unavailable"),
        ),
    ]
)
def codec_type(request: pytest.FixtureRequest) -> _CodecType:
    return request.param


def _full_frame(payload: bytes, sequence: int = 0) -> bytes:
    contents = struct.pack("<II", 12 + len(payload), sequence) + payload
    return contents + struct.pack("<I", zlib.crc32(contents))


def _split_everywhere(encoded: bytes):
    for split in range(len(encoded) + 1):
        yield encoded[:split], encoded[split:]


@pytest.mark.parametrize("mode", ALL_MODES)
def test_frame_codec_roundtrips_every_two_part_split(mode: str, monkeypatch: pytest.MonkeyPatch) -> None:
    codec = PythonFrameCodec(mode, max_payload_size=1024)
    if mode == "tcp_padded_intermediate":
        monkeypatch.setattr(
            "miniproto.connection.framing.os.urandom", lambda length: bytes([3]) + b"\xa5" * (length - 1)
        )
    encoded = codec.encode_packet(PAYLOAD)

    for left, right in _split_everywhere(encoded):
        decoder = PythonFrameCodec(mode, max_payload_size=1024)
        events = decoder.feed_data(left) + decoder.feed_data(right)
        assert events == (PayloadFrame(PAYLOAD),)


@pytest.mark.parametrize("mode", ALL_MODES)
def test_frame_codec_drains_all_coalesced_frames(mode: str, monkeypatch: pytest.MonkeyPatch) -> None:
    codec = PythonFrameCodec(mode, max_payload_size=1024)
    if mode == "tcp_padded_intermediate":
        lengths = itertools.cycle((0, 15))
        monkeypatch.setattr(
            "miniproto.connection.framing.os.urandom", lambda length: bytes([next(lengths)]) + b"\xa5" * (length - 1)
        )
    first = codec.encode_packet(PAYLOAD)
    second_payload = bytes(range(60, 116))
    second = codec.encode_packet(second_payload)

    decoder = PythonFrameCodec(mode, max_payload_size=1024)
    assert decoder.feed_data(first + second) == (PayloadFrame(PAYLOAD), PayloadFrame(second_payload))


@pytest.mark.parametrize("mode", ALL_MODES)
def test_fragmented_media_and_coalesced_frames_share_one_decoder(mode: str, codec_type: _CodecType) -> None:
    media = b"m" * (512 * 1024 + 72)
    encoder = PythonFrameCodec(mode, max_payload_size=len(media))
    decoder = codec_type(mode, max_payload_size=len(media))
    start = encoder.encode_packet(PAYLOAD)
    body = encoder.encode_packet(media)
    error = encoder.encode_packet(struct.pack("<i", -429))
    last = encoder.encode_packet(PAYLOAD[::-1])
    assert decoder.feed_transport_data(start + body[:1]) == (PAYLOAD,)
    assert decoder.feed_data(b"") == ()
    for offset in range(1, len(body) - 1, 65536):
        fragment = bytearray(body[offset : min(offset + 65536, len(body) - 1)])
        assert decoder.feed_data(memoryview(fragment)) == ()
        fragment[:] = bytes(len(fragment))
    assert decoder.feed_transport_data(body[-1:] + error + last[:-1]) == (media, TransportErrorFrame(-429))
    assert decoder.feed_data(last[-1:]) == (PayloadFrame(PAYLOAD[::-1]),)
    assert decoder.feed_transport_data(b"") == ()


@pytest.mark.parametrize("mode", ALL_MODES)
def test_fragment_completion_does_not_hide_the_next_invalid_header(mode: str, codec_type: _CodecType) -> None:
    encoder = PythonFrameCodec(mode, max_payload_size=len(PAYLOAD))
    wire = encoder.encode_packet(PAYLOAD)
    decoder = codec_type(mode, max_payload_size=len(PAYLOAD))
    assert decoder.feed_transport_data(wire[:-1]) == ()
    with pytest.raises(ProtocolValidationError, match="length"):
        decoder.feed_transport_data(wire[-1:] + b"\x00" * 4)


def test_abridged_long_header_roundtrips_at_every_split() -> None:
    payload = b"x" * (0x7F * 4)
    codec = PythonFrameCodec("tcp_abridged", max_payload_size=len(payload))
    encoded = codec.encode_packet(payload)
    assert encoded[:4] == b"\x7f\x7f\x00\x00"

    for left, right in _split_everywhere(encoded):
        decoder = PythonFrameCodec("tcp_abridged", max_payload_size=len(payload))
        events = decoder.feed_data(left) + decoder.feed_data(right)
        assert events == (PayloadFrame(payload),)


@pytest.mark.parametrize(("words", "prefix"), [(126, b"\xfe"), (127, b"\xff\x7f\x00\x00"), (256, b"\xff\x00\x01\x00")])
def test_abridged_ack_request_uses_canonical_word_count(codec_type: _CodecType, words: int, prefix: bytes) -> None:
    payload = b"data" * words
    wire = codec_type("tcp_abridged", max_payload_size=len(payload)).encode_packet(payload, quick_ack=True)
    assert wire == prefix + payload
    server = codec_type("tcp_abridged", max_payload_size=len(payload), server_side=True)
    assert server.feed_data(wire) == (PayloadFrame(payload, quick_ack_requested=True),)


@pytest.mark.parametrize(("server_side", "marker"), [(False, b"\x7f"), (True, b"\xff")])
def test_abridged_rejects_long_form_for_short_packets(codec_type: _CodecType, server_side: bool, marker: bytes) -> None:
    codec = codec_type("tcp_abridged", max_payload_size=1024, server_side=server_side)
    assert codec.feed_data(marker + b"\x7e\x00") == ()
    with pytest.raises(ProtocolValidationError, match="noncanonical"):
        codec.feed_data(b"\x00")


def test_full_frame_sequence_is_per_direction_and_crc_covers_header_and_payload(codec_type: _CodecType) -> None:
    codec = codec_type("tcp_full", max_payload_size=4)
    first = bytes.fromhex("10000000 00000000 70696e67 72c95c73")
    second = bytes.fromhex("10000000 01000000 706f6e67 5eb57bbb")
    with pytest.raises(TransportError, match="quick ACK"):
        codec.encode_packet(b"ping", quick_ack=True)
    with pytest.raises(TransportError, match="exceeds"):
        codec.encode_packet(b"toolarge")
    assert codec.encode_packet(b"ping") == first
    assert codec.encode_packet(b"pong") == second
    assert codec.feed_data(bytearray(first[:7])) == ()
    interleaved = bytearray((len(first) - 7 + len(second)) * 2)
    interleaved[::2] = first[7:] + second
    assert codec.feed_data(memoryview(interleaved)[::2]) == (PayloadFrame(b"ping"), PayloadFrame(b"pong"))


@pytest.mark.parametrize("index", [8, -1])
def test_full_frame_crc_failure_rejects_corruption(codec_type: _CodecType, index: int) -> None:
    codec = codec_type("tcp_full", max_payload_size=len(PAYLOAD))
    wire = bytearray(_full_frame(PAYLOAD))
    wire[index] ^= 0x01
    assert codec.feed_data(wire[:-1]) == ()
    with pytest.raises(ProtocolValidationError, match="CRC32"):
        codec.feed_data(wire[-1:])


@pytest.mark.parametrize("sequence", [0, 2, 0xFFFFFFFF])
def test_full_frame_rejects_duplicate_or_skipped_sequence_at_header(codec_type: _CodecType, sequence: int) -> None:
    codec = codec_type("tcp_full", max_payload_size=4)
    assert codec.feed_data(_full_frame(b"ping")) == (PayloadFrame(b"ping"),)
    with pytest.raises(ProtocolValidationError, match="sequence"):
        codec.feed_data(_full_frame(b"pong", sequence)[:8])


@pytest.mark.parametrize("mode", ALL_MODES)
@pytest.mark.parametrize("payload", [b"", b"x", b"12345"])
def test_frame_codec_requires_nonempty_aligned_mtproto_payload(
    codec_type: _CodecType, mode: str, payload: bytes
) -> None:
    with pytest.raises(TransportError, match="divisible by 4"):
        codec_type(mode, max_payload_size=8).encode_packet(payload)


@pytest.mark.parametrize(
    ("mode", "header"),
    [
        ("tcp_abridged", b"\x00"),
        ("tcp_intermediate", struct.pack("<I", 0)),
        ("tcp_intermediate", struct.pack("<I", 7)),
        ("tcp_padded_intermediate", struct.pack("<I", 3)),
        ("tcp_full", struct.pack("<I", 0)),
        ("tcp_full", struct.pack("<I", 12)),
        ("tcp_full", struct.pack("<I", 17)),
    ],
)
def test_impossible_frame_lengths_fail_without_buffering_body(codec_type: _CodecType, mode: str, header: bytes) -> None:
    with pytest.raises(ProtocolValidationError, match="length"):
        codec_type(mode, max_payload_size=1024).feed_data(header)


@pytest.mark.parametrize(
    ("mode", "encoded"),
    [
        ("tcp_abridged", QUICK_ACK_TOKEN.to_bytes(4, "big")),
        ("tcp_intermediate", QUICK_ACK_TOKEN.to_bytes(4, "little")),
        (
            "tcp_padded_intermediate",
            (11).to_bytes(4, "little") + b"\xff\xff\xff\xff" + QUICK_ACK_TOKEN.to_bytes(4, "little") + b"pad",
        ),
    ],
)
def test_frame_codec_decodes_official_quick_ack_wire_forms_at_every_split(mode: str, encoded: bytes) -> None:
    for left, right in _split_everywhere(encoded):
        decoder = PythonFrameCodec(mode, max_payload_size=1024)
        events = decoder.feed_data(left) + decoder.feed_data(right)
        assert events == (QuickAckFrame(QUICK_ACK_TOKEN),)


@pytest.mark.parametrize(
    ("mode", "expected_prefix"), [("tcp_abridged", b"\x8a"), ("tcp_intermediate", (0x80000028).to_bytes(4, "little"))]
)
def test_frame_codec_sets_quick_ack_request_bit(mode: str, expected_prefix: bytes) -> None:
    encoded = PythonFrameCodec(mode, max_payload_size=1024).encode_packet(PAYLOAD, quick_ack=True)
    assert encoded.startswith(expected_prefix)
    assert encoded[len(expected_prefix) :] == PAYLOAD

    server_decoder = PythonFrameCodec(mode, max_payload_size=1024, server_side=True)
    assert server_decoder.feed_data(encoded) == (PayloadFrame(PAYLOAD, quick_ack_requested=True),)


def test_padded_intermediate_sets_quick_ack_bit_and_adds_random_padding(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("miniproto.connection.framing.os.urandom", lambda length: bytes([15]) + b"\xa5" * (length - 1))
    encoded = PythonFrameCodec("tcp_padded_intermediate", max_payload_size=1024).encode_packet(PAYLOAD, quick_ack=True)
    assert int.from_bytes(encoded[:4], "little") == 0x80000037
    assert encoded[4 : 4 + len(PAYLOAD)] == PAYLOAD
    assert encoded[-15:] == b"\xa5" * 15
    server_decoder = PythonFrameCodec("tcp_padded_intermediate", max_payload_size=1024, server_side=True)
    assert server_decoder.feed_data(encoded) == (PayloadFrame(PAYLOAD, quick_ack_requested=True),)


def test_padded_intermediate_recovers_unencrypted_and_encrypted_boundaries(codec_type: _CodecType) -> None:
    plain = struct.pack("<QQI", 0, 5, 4) + b"body"
    for payload in (plain, PAYLOAD):
        codec = codec_type("tcp_padded_intermediate", max_payload_size=len(payload))
        for pad in range(16):
            wire = struct.pack("<I", len(payload) + pad) + payload + bytes(range(pad))
            assert codec.feed_data(wire) == (PayloadFrame(payload),)


def test_padded_intermediate_allows_exact_quick_ack_padding_range(codec_type: _CodecType) -> None:
    codec = codec_type("tcp_padded_intermediate", max_payload_size=1024)
    for pad in range(9):
        wire = struct.pack("<III", 8 + pad, 0xFFFFFFFF, QUICK_ACK_TOKEN) + bytes(range(pad))
        assert codec.feed_data(wire) == (QuickAckFrame(QUICK_ACK_TOKEN),)


@pytest.mark.parametrize("suffix", [b"", b"abc", struct.pack("<I", 123), struct.pack("<I", QUICK_ACK_TOKEN) + bytes(9)])
def test_padded_intermediate_rejects_malformed_ack_without_treating_marker_as_error(
    codec_type: _CodecType, suffix: bytes
) -> None:
    codec = codec_type("tcp_padded_intermediate", max_payload_size=1024)
    with pytest.raises(ProtocolValidationError, match="quick ACK"):
        codec.feed_data(struct.pack("<II", len(suffix) + 4, 0xFFFFFFFF) + suffix)


def test_client_cannot_send_padded_ack_token_instead_of_data(codec_type: _CodecType) -> None:
    codec = codec_type("tcp_padded_intermediate", max_payload_size=1024, server_side=True)
    with pytest.raises(ProtocolValidationError, match="quick ACK"):
        codec.feed_data(struct.pack("<III", 8, 0xFFFFFFFF, QUICK_ACK_TOKEN))


@pytest.mark.parametrize("mode", ALL_MODES)
def test_transport_error_is_recognized_only_after_a_complete_normal_frame(mode: str, codec_type: _CodecType) -> None:
    code = -429
    payload = code.to_bytes(4, "little", signed=True)
    if mode == "tcp_abridged":
        encoded = b"\x01" + payload
    elif mode == "tcp_intermediate":
        encoded = b"\x04\x00\x00\x00" + payload
    elif mode == "tcp_full":
        encoded = _full_frame(payload)
    else:
        encoded = b"\x07\x00\x00\x00" + payload + b"pad"
    codec = codec_type(mode, max_payload_size=1024)
    assert codec.feed_data(encoded[:-1]) == ()
    assert codec.feed_data(encoded[-1:]) == (TransportErrorFrame(code),)


def test_abridged_payload_bytes_that_look_like_negative_error_remain_payload() -> None:
    payload = b"\x53\xfe\xff\xff" + bytes(range(4, 40))
    codec = PythonFrameCodec("tcp_abridged", max_payload_size=1024)
    encoded = codec.encode_packet(payload)
    assert int.from_bytes(encoded[:4], "little", signed=True) < 0
    assert codec.feed_data(encoded) == (PayloadFrame(payload),)


@pytest.mark.parametrize(
    ("mode", "header"),
    [
        ("tcp_abridged", b"\x7f\x01\x01\x00"),
        ("tcp_intermediate", (1025).to_bytes(4, "little")),
        ("tcp_padded_intermediate", (1040).to_bytes(4, "little")),
        ("tcp_full", (1040).to_bytes(4, "little")),
    ],
)
def test_frame_codec_rejects_oversized_length_as_soon_as_header_is_complete(
    mode: str, header: bytes, codec_type: _CodecType
) -> None:
    codec = codec_type(mode, max_payload_size=1024)
    with pytest.raises(ProtocolValidationError, match="exceeds"):
        codec.feed_data(header)


def test_frame_codec_rejects_abridged_unaligned_payload() -> None:
    with pytest.raises(TransportError, match="divisible by 4"):
        PythonFrameCodec("tcp_abridged", max_payload_size=1024).encode_packet(b"abc")


def test_frame_codec_rejects_unknown_mode() -> None:
    with pytest.raises(ValueError, match="unsupported transport mode"):
        PythonFrameCodec("unknown", max_payload_size=1024)


def test_frame_codec_factory_falls_back_only_when_native_capability_is_unavailable(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(framing_module, "_native_codec_type", lambda: None)
    assert isinstance(create_frame_codec("tcp_intermediate", max_payload_size=1024), PythonFrameCodec)


def test_native_codec_errors_are_not_retried_through_python(monkeypatch: pytest.MonkeyPatch) -> None:
    class ExplodingNativeCodec:
        def __init__(self, mode: str, max_payload_size: int, server_side: bool) -> None:
            del mode, max_payload_size, server_side

        def encode_packet(self, payload: bytes, quick_ack: bool = False) -> bytes:
            del payload, quick_ack
            raise ValueError("native malformed input")

        def feed_data(self, data: bytes) -> list[tuple[int, bytes, int, bool]]:
            del data
            raise ValueError("native malformed input")

        def feed_transport_data(self, data: bytes) -> list[bytes | int]:
            del data
            raise ValueError("native malformed input")

    monkeypatch.setattr(framing_module, "_native_codec_type", lambda: ExplodingNativeCodec)
    codec = create_frame_codec("tcp_intermediate", max_payload_size=1024)
    assert isinstance(codec, NativeFrameCodec)
    with pytest.raises(TransportError, match="native malformed input"):
        codec.encode_packet(b"data")
    with pytest.raises(ProtocolValidationError, match="native malformed input"):
        codec.feed_data(b"\x04\x00\x00\x00data")
    with pytest.raises(ProtocolValidationError, match="native malformed input"):
        codec.feed_transport_data(b"\x04\x00\x00\x00data")


@pytest.mark.skipif(not native_transport_available(), reason="native extension was not built for this interpreter")
@pytest.mark.parametrize("mode", ALL_MODES)
def test_native_frame_codec_matches_python_for_fragmented_and_coalesced_frames(mode: str) -> None:
    second_payload = bytes(range(60, 116))
    expected = (PayloadFrame(PAYLOAD), PayloadFrame(second_payload))

    for encoder_type in (PythonFrameCodec, NativeFrameCodec):
        encoder = encoder_type(mode, max_payload_size=1024)
        wire = encoder.encode_packet(PAYLOAD) + encoder.encode_packet(second_payload)
        for decoder_type in (PythonFrameCodec, NativeFrameCodec):
            decoder = decoder_type(mode, max_payload_size=1024)
            events = ()
            for byte in wire:
                events += decoder.feed_data(bytes([byte]))
            assert events == expected
        native = NativeFrameCodec(mode, max_payload_size=1024)
        assert native.feed_transport_data(memoryview(wire)) == (PAYLOAD, second_payload)


@pytest.mark.skipif(not native_transport_available(), reason="native extension was not built for this interpreter")
@pytest.mark.parametrize(
    ("mode", "encoded"),
    [
        ("tcp_abridged", QUICK_ACK_TOKEN.to_bytes(4, "big")),
        ("tcp_intermediate", QUICK_ACK_TOKEN.to_bytes(4, "little")),
        (
            "tcp_padded_intermediate",
            (8).to_bytes(4, "little") + b"\xff\xff\xff\xff" + QUICK_ACK_TOKEN.to_bytes(4, "little"),
        ),
    ],
)
def test_native_frame_codec_matches_python_for_quick_ack(mode: str, encoded: bytes) -> None:
    assert NativeFrameCodec(mode, max_payload_size=1024).feed_data(encoded) == PythonFrameCodec(
        mode, max_payload_size=1024
    ).feed_data(encoded)


def test_native_codec_allows_simultaneous_encoding_and_receiving() -> None:
    native = pytest.importorskip("miniproto._native")
    payload = bytes(range(64)) * 512
    codec = native.TransportCodec("tcp_intermediate", len(payload))
    frame = len(payload).to_bytes(4, "little") + payload
    start = Barrier(2)

    def encode() -> None:
        start.wait()
        for _ in range(256):
            assert codec.encode_packet(payload) == frame

    def receive() -> None:
        start.wait()
        for _ in range(256):
            assert codec.feed_transport_data(frame) == [payload]

    with ThreadPoolExecutor(2) as workers:
        writer = workers.submit(encode)
        reader = workers.submit(receive)
        writer.result(timeout=10)
        reader.result(timeout=10)


class _RecordingWriter:
    def __init__(self) -> None:
        self.transport = self
        self.reader = asyncio.StreamReader()
        self.writes: list[bytes] = []
        self.blocked = False
        self.closed = False
        self.aborted = False

    async def connect(self, endpoint: ConnectionEndpoint | str, config: TransportConfig | int) -> StreamPair:
        return self.reader, cast(asyncio.StreamWriter, self)

    def get_extra_info(self, name: str) -> None:
        return None

    def is_closing(self) -> bool:
        return self.closed

    def write(self, data: bytes) -> None:
        self.writes.append(data)

    async def drain(self) -> None:
        if self.blocked:
            await asyncio.Future()

    def abort(self) -> None:
        self.closed = True
        self.aborted = True

    def close(self) -> None:
        self.closed = True

    async def wait_closed(self) -> None:
        pass


class _VectoredWriter(_RecordingWriter):
    def __init__(self) -> None:
        super().__init__()
        self.batches: list[tuple[bytes, ...]] = []
        self.fail = False

    def writelines(self, parts: tuple[bytes, ...]) -> None:
        self.batches.append(parts)
        if self.fail:
            raise OSError("vectored write failed")
        self.writes.append(b"".join(parts))


@pytest.mark.parametrize("mode", ALL_MODES)
def test_vectored_media_write_interleaves_with_small_packets(
    mode: TransportMode, codec_type: _CodecType, monkeypatch: pytest.MonkeyPatch
) -> None:
    if codec_type is PythonFrameCodec:
        monkeypatch.setattr(framing_module, "_native_codec_type", lambda: None)

    async def run() -> None:
        media = b"m" * (512 * 1024 + 72)
        writer = _VectoredWriter()
        transport = await open_transport(
            ConnectionEndpoint("localhost", 443),
            TransportConfig(mode=mode, max_payload_size=len(media)),
            connector=writer.connect,
        )
        try:
            await transport.send(PAYLOAD)
            with pytest.raises(TransportError, match="divisible"):
                await transport.send(media[:-1])
            if mode == "tcp_full":
                with pytest.raises(TransportError, match="quick ACK"):
                    await transport.send(media, quick_ack=True)
            await transport.send(media, quick_ack=mode != "tcp_full")
            await transport.send(PAYLOAD[::-1])
            assert len(writer.batches) == 1
            server = PythonFrameCodec(mode, max_payload_size=len(media), server_side=True)
            assert server.feed_data(b"".join(writer.writes[-3:])) == (
                PayloadFrame(PAYLOAD),
                PayloadFrame(media, quick_ack_requested=mode != "tcp_full"),
                PayloadFrame(PAYLOAD[::-1]),
            )
        finally:
            await transport.close()

    asyncio.run(run())


@pytest.mark.parametrize("timeout", [True, False])
def test_failed_vectored_write_disables_connection_without_resending(timeout: bool) -> None:
    async def run() -> None:
        writer = _VectoredWriter()
        transport = await open_transport(
            ConnectionEndpoint("localhost", 443),
            TransportConfig(mode="tcp_full", write_timeout=0.01),
            connector=writer.connect,
        )
        try:
            writer.blocked = timeout
            writer.fail = not timeout
            payload = b"m" * (512 * 1024)
            async with asyncio.timeout(1):
                with pytest.raises(TransportTimeout if timeout else TransportError, match="write"):
                    await transport.send(payload)
            assert writer.closed and not transport.is_connected
            assert writer.aborted is timeout
            assert len(writer.batches) == 1
            assert b"".join(writer.batches[0]) == _full_frame(payload)
            with pytest.raises(TransportClosed):
                await transport.send(PAYLOAD)
        finally:
            await transport.close()

    asyncio.run(run())


def test_peer_close_after_final_packets_keeps_payload_and_transport_error_readable() -> None:
    async def run() -> None:
        writer = _RecordingWriter()
        transport = await open_transport(
            ConnectionEndpoint("localhost", 443), TransportConfig(mode="tcp_full"), connector=writer.connect
        )
        try:
            writer.reader.feed_data(_full_frame(PAYLOAD) + _full_frame(struct.pack("<i", -429), 1))
            writer.reader.feed_eof()
            writer.close()
            assert not transport.is_connected
            assert await transport.recv() == PAYLOAD
            with pytest.raises(TransportFlood):
                await transport.recv()
            with pytest.raises(TransportClosed):
                await transport.recv()
        finally:
            await transport.close()

    asyncio.run(run())


def test_queued_ack_error_and_payload_keep_wire_order_across_idle_period() -> None:
    async def run() -> None:
        writer = _RecordingWriter()
        encoder = PythonFrameCodec("tcp_intermediate", max_payload_size=len(PAYLOAD))
        writer.reader.feed_data(
            encoder.encode_packet(PAYLOAD)
            + struct.pack("<I", QUICK_ACK_TOKEN)
            + encoder.encode_packet(struct.pack("<i", -444))
            + encoder.encode_packet(PAYLOAD[::-1])
        )
        transport = await open_transport(
            ConnectionEndpoint("localhost", 443),
            TransportConfig(mode="tcp_intermediate", read_timeout=0.02),
            connector=writer.connect,
        )
        try:
            assert await transport.recv() == PAYLOAD
            await asyncio.sleep(0.04)
            assert await transport.recv() == QuickAckFrame(QUICK_ACK_TOKEN)
            with pytest.raises(TransportError) as raised:
                await transport.recv()
            assert raised.value.code == 444
            assert await transport.recv() == PAYLOAD[::-1]
            async with asyncio.timeout(1):
                with pytest.raises(TransportTimeout):
                    await transport.recv()
            assert writer.aborted
        finally:
            await transport.close()

    asyncio.run(run())


@pytest.mark.parametrize("code", [403, 404, 429, 444, 500])
def test_transport_errors_expose_machine_readable_server_code(code: int) -> None:
    async def run() -> None:
        writer = _RecordingWriter()
        writer.reader.feed_data(_full_frame(struct.pack("<i", -code)))
        transport = await open_transport(
            ConnectionEndpoint("localhost", 443), TransportConfig(mode="tcp_full"), connector=writer.connect
        )
        try:
            with pytest.raises(TransportFlood if code == 429 else TransportError) as raised:
                await transport.recv()
            assert raised.value.code == code
            assert TransportError("socket failure").code is None
        finally:
            await transport.close()

    asyncio.run(run())


@pytest.mark.parametrize(
    ("mode", "tag"),
    [
        ("tcp_abridged", b"\xef"),
        ("tcp_intermediate", b"\xee" * 4),
        ("tcp_padded_intermediate", b"\xdd" * 4),
        ("tcp_full", b""),
    ],
)
def test_stream_sends_one_initial_tag_per_connection_and_resets_framing(mode: TransportMode, tag: bytes) -> None:
    async def run() -> None:
        writers: list[_RecordingWriter] = []

        async def connect(
            endpoint: ConnectionEndpoint, config: TransportConfig
        ) -> tuple[asyncio.StreamReader, asyncio.StreamWriter]:
            writer = _RecordingWriter()
            peer = PythonFrameCodec(mode, max_payload_size=len(PAYLOAD))
            writer.reader.feed_data(peer.encode_packet(PAYLOAD) + peer.encode_packet(PAYLOAD[::-1]))
            writers.append(writer)
            return await writer.connect(endpoint, config)

        transport = await open_transport(
            ConnectionEndpoint("localhost", 443), TransportConfig(mode=mode), connector=connect
        )
        for connection in range(2):
            try:
                await transport.connect()
                assert len(writers) == connection + 1
                writes = writers[-1].writes
                assert writes == ([tag] if tag else [])
                assert await transport.recv() == PAYLOAD
                await transport.send(PAYLOAD)
                await transport.send(PAYLOAD[::-1])
                server = PythonFrameCodec(mode, max_payload_size=len(PAYLOAD), server_side=True)
                assert server.feed_data(b"".join(writes[-2:])) == (PayloadFrame(PAYLOAD), PayloadFrame(PAYLOAD[::-1]))
            finally:
                await transport.close()
            assert writers[-1].closed

    asyncio.run(run())


@pytest.mark.parametrize("block_at_handshake", [False, True])
def test_connect_deadline_bounds_custom_connector_and_framing_handshake(block_at_handshake: bool) -> None:
    async def run() -> None:
        writer = _RecordingWriter()
        writer.blocked = True

        async def connect(
            endpoint: ConnectionEndpoint, config: TransportConfig
        ) -> tuple[asyncio.StreamReader, asyncio.StreamWriter]:
            if not block_at_handshake:
                await asyncio.Future()
            return await writer.connect(endpoint, config)

        async with asyncio.timeout(1):
            with pytest.raises(TransportTimeout, match="connect"):
                await open_transport(
                    ConnectionEndpoint("localhost", 443), TransportConfig(connect_timeout=0.01), connector=connect
                )
        if block_at_handshake:
            assert writer.aborted
            assert writer.writes == [b"\xef"]

    asyncio.run(run())


def test_timed_out_write_closes_stream_before_another_packet_can_be_sent() -> None:
    async def run() -> None:
        writer = _RecordingWriter()

        transport = await open_transport(
            ConnectionEndpoint("localhost", 443),
            TransportConfig(mode="tcp_full", write_timeout=0.01),
            connector=writer.connect,
        )
        try:
            writer.blocked = True
            with pytest.raises(TransportTimeout, match="write"):
                await transport.send(PAYLOAD)
            assert not transport.is_connected
            assert writer.aborted
            with pytest.raises(TransportError, match="not connected"):
                await transport.send(PAYLOAD)
            assert writer.writes == [_full_frame(PAYLOAD)]
        finally:
            await transport.close()

    asyncio.run(run())


@pytest.mark.parametrize("malformed", [False, True])
def test_stalled_or_malformed_read_aborts_custom_stream(malformed: bool) -> None:
    async def run() -> None:
        writer = _RecordingWriter()
        transport = await open_transport(
            ConnectionEndpoint("localhost", 443), TransportConfig(read_timeout=0.02), connector=writer.connect
        )
        try:
            if malformed:
                writer.reader.feed_data(b"\x00")
            async with asyncio.timeout(1):
                with pytest.raises(ProtocolValidationError if malformed else TransportTimeout):
                    await transport.recv()
            assert not transport.is_connected
            assert writer.aborted
        finally:
            await transport.close()

    asyncio.run(run())


def test_overlapping_connections_and_late_reads_cannot_replace_new_stream_state() -> None:
    async def run() -> None:
        first, second = _RecordingWriter(), _RecordingWriter()
        available = iter((first, second))

        async def connect(endpoint: ConnectionEndpoint, config: TransportConfig) -> StreamPair:
            await asyncio.sleep(0)
            return await next(available).connect(endpoint, config)

        transport = TcpFullTransport(
            ConnectionEndpoint("localhost", 443), TransportConfig(mode="tcp_full"), connector=connect
        )
        async with asyncio.timeout(1):
            await asyncio.gather(transport.connect(), transport.connect())
            late_read = asyncio.create_task(transport.recv())
            await asyncio.sleep(0)
            await transport.close()
            assert first.closed
            await transport.connect()
            try:
                first.reader.feed_data(_full_frame(b"old!"))
                with pytest.raises(TransportClosed):
                    await late_read
                assert transport.is_connected
                second.reader.feed_data(_full_frame(b"new!"))
                assert await transport.recv() == b"new!"
            finally:
                await transport.close()
            assert second.closed

    asyncio.run(run())


@pytest.mark.parametrize(
    ("proxy", "response"),
    [
        ("http://proxy.example", b"HTTP/1.1 103 Early Hints\r\n\r\nHTTP/1.1 204 Connected\r\n\r\n"),
        ("http://proxy.example", b"HTTP/1.0 200 OK\r\nContent-Length: 42\r\n\r\n"),
        ("socks5://user:pass@proxy.example", b"\x05\x02\x01\x00\x05\x00\x00\x04" + bytes(18)),
    ],
)
def test_proxy_negotiation_preserves_following_tunnel_bytes(
    monkeypatch: pytest.MonkeyPatch, proxy: str, response: bytes
) -> None:
    async def run() -> None:
        writer = _RecordingWriter()
        monkeypatch.setattr(asyncio, "open_connection", writer.connect)
        writer.reader.feed_data(response + b"wire")
        reader, stream = await default_stream_connector(
            ConnectionEndpoint("localhost", 443), TransportConfig(proxy=proxy)
        )
        assert await reader.readexactly(4) == b"wire"
        if proxy.startswith("socks"):
            assert writer.writes[1] == b"\x01\x04user\x04pass"
        stream.close()

    asyncio.run(run())


@pytest.mark.parametrize(
    ("proxy", "response"),
    [
        ("http://proxy.example", b"garbage 200 Invalid\r\n\r\n"),
        ("http://proxy.example", b"HTTP/1.1 407 untrusted-reason\r\n\r\n"),
        ("http://proxy.example", b"HTTP/1.1 101 Switching Protocols\r\n\r\n"),
        ("socks5://proxy.example", b"\x05\x00\x05\x00\x01\x01" + bytes(6)),
        ("socks5://user:@proxy.example", b"\x05\x02"),
    ],
)
def test_proxy_rejects_malformed_or_unsupported_negotiation(
    monkeypatch: pytest.MonkeyPatch, proxy: str, response: bytes
) -> None:
    async def run() -> None:
        writer = _RecordingWriter()
        monkeypatch.setattr(asyncio, "open_connection", writer.connect)
        writer.reader.feed_data(response)
        writer.reader.feed_eof()
        with pytest.raises(TransportError) as raised:
            await default_stream_connector(ConnectionEndpoint("localhost", 443), TransportConfig(proxy=proxy))
        assert writer.closed
        assert "untrusted-reason" not in str(raised.value)

    asyncio.run(run())


@pytest.mark.parametrize(
    "mode, tag", [("tcp_abridged", 0xEF), ("tcp_intermediate", 0xEE), ("tcp_padded_intermediate", 0xDD)]
)
@pytest.mark.parametrize(
    "proxy, test_mode, media_only", [(False, False, False), (True, False, False), (True, True, True)]
)
def test_obfuscated_stream_preserves_counter_offsets_across_frames_and_reads(
    mode: TransportMode, tag: int, proxy: bool, test_mode: bool, media_only: bool, monkeypatch: pytest.MonkeyPatch
) -> None:
    import hashlib

    from miniproto.connection import obfuscation
    from miniproto.crypto.native import aes_256_ctr_crypt

    seed = bytes(range(64))
    invalid_prefixes = (b"\xef", b"\xdd" * 4, b"\xee" * 4, b"GET ", b"POST", b"HEAD", bytes(8))
    seeds = iter((*[prefix + seed[len(prefix) :] for prefix in invalid_prefixes], seed))
    secret = bytes(range(16)) if proxy else b""
    endpoint = ConnectionEndpoint("origin.test", 443, dc_id=4, test_mode=test_mode, media_only=media_only)
    config = TransportConfig(
        mode=mode, obfuscated=not proxy, proxy=f"mtproxy://proxy.test:4444?secret={secret.hex()}" if proxy else None
    )

    def wire_key(key: bytes) -> bytes:
        return hashlib.sha256(key + secret).digest() if proxy else key

    async def scenario() -> None:
        writer = _VectoredWriter()

        async def connect(destination: ConnectionEndpoint, options: TransportConfig) -> StreamPair:
            assert destination == (ConnectionEndpoint("proxy.test", 4444) if proxy else endpoint)
            assert options.proxy is None
            return await writer.connect(destination, options)

        with monkeypatch.context() as patch:
            patch.setattr(obfuscation.secrets, "token_bytes", lambda length: next(seeds))
            transport = await open_transport(endpoint, config, connector=connect)
        try:
            assert len(writer.writes) == 1
            header = writer.writes[0]
            assert len(header) == 64 and header[:56] == seed[:56]
            data = [PAYLOAD, bytes(range(32)) * 8192 + bytes(8), PAYLOAD]
            for part in data:
                await transport.send(part)
            # One independent whole-stream transform checks every short write, including the first 64 bytes
            plain = aes_256_ctr_crypt(b"".join(writer.writes), wire_key(seed[8:40]), seed[40:56])
            assert plain[56:60] == bytes([tag]) * 4
            if proxy:
                dc = 10004 if test_mode else 4
                assert int.from_bytes(plain[60:62], "little", signed=True) == (-dc if media_only else dc)
            else:
                assert plain[60:64] == seed[60:64]
            peer = PythonFrameCodec(mode, max_payload_size=1024 * 1024, server_side=True)
            assert peer.feed_data(plain[64:]) == tuple(PayloadFrame(part) for part in data)
            reversed_seed = seed[::-1]
            response = aes_256_ctr_crypt(
                b"".join(peer.encode_packet(part) for part in data), wire_key(reversed_seed[8:40]), reversed_seed[40:56]
            )
            receive = asyncio.create_task(transport.recv())
            for piece in (response[:3], response[3:9], response[9:91], response[91:]):
                writer.reader.feed_data(piece)
                await asyncio.sleep(0)
            assert await asyncio.wait_for(receive, 1) == data[0]
            assert [await transport.recv(), await transport.recv()] == data[1:]
        finally:
            await transport.close()
        assert writer.closed

    asyncio.run(scenario())


def test_obfuscated_reconnect_uses_fresh_preamble_and_resets_stream_counter() -> None:
    async def scenario() -> None:
        writers = []

        async def connect(destination: ConnectionEndpoint, config: TransportConfig) -> StreamPair:
            writer = _RecordingWriter()
            writers.append(writer)
            return await writer.connect(destination, config)

        transport = await open_transport(
            ConnectionEndpoint("origin.test", 443), TransportConfig(obfuscated=True), connector=connect
        )
        for _ in range(2):
            await transport.connect()
            await transport.send(PAYLOAD)
            await transport.close()
        assert len(writers) == 2
        assert all(len(writer.writes[0]) == 64 for writer in writers)
        assert writers[0].writes[0] != writers[1].writes[0]
        assert writers[0].writes[1] != writers[1].writes[1]

    asyncio.run(scenario())


def test_obfuscated_stream_bundled_backend_matches_one_continuous_transform(monkeypatch: pytest.MonkeyPatch) -> None:
    import sys

    from miniproto.connection.obfuscation import _stream
    from miniproto.crypto.native import aes_256_ctr_crypt

    key, iv = bytes(range(32)), bytes(range(16))
    payloads = [bytes([index]) * size for index, size in enumerate((5, 0, 77, 9, 1, 16, 512, 314))]
    expected = aes_256_ctr_crypt(b"".join(payloads), key, iv)
    with monkeypatch.context() as patch:
        patch.setitem(sys.modules, "cryptography.hazmat.primitives.ciphers", None)
        transform = _stream(key, iv)
    assert b"".join(transform(data) for data in payloads) == expected


def test_mtproxy_requires_a_valid_secret_and_dc_without_falling_back_to_direct_tcp() -> None:
    from miniproto.connection.obfuscation import mtproxy_address

    secret = "01" * 16
    for url in (
        "mtproxy://host:443",
        f"mtproxy://host?secret={secret}",
        f"mtproxy://host:443?secret={secret}&secret={secret}",
        f"mtproxy://host:443?secret=ee{secret}",
        f"mtproxy://name:password@host:443?secret={secret}",
        f"mtproxy://host:443?secret={secret}ff22",
    ):
        with pytest.raises(TransportError) as caught:
            mtproxy_address(url)
        assert secret not in str(caught.value)

    async def scenario() -> None:
        url = f"mtproxy://host:443?secret=dd{secret}"
        assert secret not in repr(TransportConfig(proxy=url))
        writer = _RecordingWriter()
        with pytest.raises(TransportError, match="datacenter ID"):
            await open_transport(ConnectionEndpoint("test", 80), TransportConfig(proxy=url), connector=writer.connect)
        assert not writer.writes
        transport = await open_transport(
            ConnectionEndpoint("test", 80, dc_id=2), TransportConfig(proxy=url), connector=writer.connect
        )
        assert len(writer.writes[0]) == 64
        from miniproto.connection.tcp_intermediate import TcpPaddedIntermediateTransport

        assert isinstance(transport, TcpPaddedIntermediateTransport)
        await transport.close()

    asyncio.run(scenario())


@pytest.mark.parametrize(
    ("protocol", "media", "test_mode", "host", "port", "path"),
    [
        ("http", False, False, "149.154.175.50", 80, "/api"),
        ("ws", False, True, "149.154.175.50", 80, "/apis"),
        ("https", False, False, "pluto.web.telegram.org", 443, "/apiw1"),
        ("wss", True, True, "pluto-1.web.telegram.org", 443, "/apiws_test"),
    ],
)
def test_web_destination_uses_telegram_tls_names_and_environment_suffixes(
    protocol: str, media: bool, test_mode: bool, host: str, port: int, path: str
) -> None:
    from miniproto.connection._web import web_destination

    target, authority, resource = web_destination(
        ConnectionEndpoint("149.154.175.50", 5222, dc_id=1, test_mode=test_mode, media_only=media), protocol
    )
    assert (target.host, target.port, authority, resource) == (host, port, host, path)
    assert web_destination(ConnectionEndpoint("::1", 8080), "http")[1] == "[::1]:8080"
    with pytest.raises(TransportError, match="TLS web hostname"):
        web_destination(ConnectionEndpoint("endpoint", 443, dc_id=203), "wss")
    with pytest.raises(TransportError, match="port 80"):
        web_destination(ConnectionEndpoint("endpoint", 443, dc_id=1, this_port_only=True), "http")


def test_padded_handshake_uses_plain_message_length_within_the_original_frame_cap(codec_type: _CodecType) -> None:
    # Live test-DC resPQ replies can contain 126 additional bytes after the declared 80-byte body
    body = struct.pack("<I", 0x05162463) + bytes(76)
    plain = struct.pack("<QQI", 0, 5, len(body)) + body
    for extra in (15, 16, 126, 255):
        payload = plain + b"x" * extra
        wire = struct.pack("<I", len(payload)) + payload
        for split in (0, 2, 4, 17, 24, 102, len(wire)):
            codec = codec_type("tcp_padded_intermediate", max_payload_size=512)
            assert codec.feed_data(wire[:split]) + codec.feed_data(wire[split:]) == (PayloadFrame(plain),)
    codec = codec_type("tcp_padded_intermediate", max_payload_size=128)
    with pytest.raises(ProtocolValidationError):
        codec.feed_data(struct.pack("<I", 128 + 16))
    for size in (-4, 79, 84):
        malformed = struct.pack("<QQi", 0, 5, size) + body
        codec = codec_type("tcp_padded_intermediate", max_payload_size=128)
        with pytest.raises(ProtocolValidationError):
            codec.feed_data(struct.pack("<I", len(malformed)) + malformed)
