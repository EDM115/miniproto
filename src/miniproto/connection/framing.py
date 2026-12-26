"""Stateful MTProto TCP transport framing.

The codec is deliberately independent from sockets: callers may feed arbitrary
fragments and every complete frame is drained before another read is needed.
"""

from __future__ import annotations

import io
import os
import struct
import zlib
from dataclasses import dataclass
from importlib import import_module
from typing import Protocol, cast

from miniproto.config import TransportMode
from miniproto.connection.transport import TransportError
from miniproto.errors import ProtocolValidationError

_ABRIDGED_LONG_MARKER = 0x7F
_QUICK_ACK_MASK = 0x80000000
_PADDED_QUICK_ACK_MARKER = b"\xff\xff\xff\xff"
_MAX_TRANSPORT_PADDING = 15
_FULL_OVERHEAD = 12


@dataclass(frozen=True, slots=True)
class PayloadFrame:
    """A decoded MTProto transport payload.

    Args:
        payload: Complete MTProto packet bytes with transport framing removed.
        quick_ack_requested: Whether a server-side decoder observed the peer's
            request for a transport-level quick acknowledgement.
    """

    payload: bytes
    quick_ack_requested: bool = False


@dataclass(frozen=True, slots=True)
class QuickAckFrame:
    """A transport-level quick acknowledgement emitted by Telegram.

    Args:
        token: The opaque acknowledgement token correlated by the sender with a
            requested encrypted packet acknowledgement. It does not indicate an
            RPC result or successful MTProto message processing.
    """

    token: int


@dataclass(frozen=True, slots=True)
class TransportErrorFrame:
    """A negative MTProto transport error code decoded from a frame.

    Args:
        code: Signed protocol error code. The transport converts this to a
            domain exception before exposing a received payload to callers.
    """

    code: int


FrameEvent = PayloadFrame | QuickAckFrame | TransportErrorFrame


class TransportFrameCodec(Protocol):
    """Incrementally encode and decode one MTProto TCP framing mode."""

    def encode_packet(self, payload: bytes, *, quick_ack: bool = False) -> bytes:
        """Frame a bounded payload, optionally marking it for a quick ACK.

        Args:
            payload: Unframed MTProto packet bytes to place on the wire.
            quick_ack: Whether to set the mode-specific quick-ACK request flag.
        """
        ...

    def feed_data(self, data: bytes | bytearray | memoryview) -> tuple[FrameEvent, ...]:
        """Consume a byte fragment and return every complete decoded event.

        Args:
            data: Newly received transport bytes, which may end mid-frame.
        """
        ...


class PythonFrameCodec:
    """Pure-Python incremental encoder/decoder for Telegram TCP transports."""

    __slots__ = ("_buffer", "_max_payload_size", "_mode", "_recv_seq_no", "_required", "_send_seq_no", "_server_side")

    def __init__(self, mode: TransportMode | str, *, max_payload_size: int, server_side: bool = False) -> None:
        """Create an incremental codec for a TCP transport mode.

        Args:
            mode: ``tcp_abridged``, ``tcp_intermediate``, ``tcp_padded_intermediate`` or ``tcp_full``.
            max_payload_size: Maximum unframed MTProto payload size in bytes.
            server_side: Decode a peer quick-ACK request as a payload flag
                rather than treating an incoming quick-ACK marker as a receipt.

        Raises:
            ValueError: If the mode is unsupported or the size bound is not
                positive.
        """
        if mode not in {"tcp_abridged", "tcp_intermediate", "tcp_padded_intermediate", "tcp_full"}:
            raise ValueError(f"unsupported transport mode: {mode!r}")
        if max_payload_size <= 0:
            raise ValueError("max_payload_size must be positive")
        self._mode = mode
        self._max_payload_size = max_payload_size
        self._buffer: io.BytesIO | None = None
        self._required = 0
        self._server_side = server_side
        self._send_seq_no = 0
        self._recv_seq_no = 0

    def encode_packet(self, payload: bytes, *, quick_ack: bool = False) -> bytes:
        """Return one complete framed packet.

        Args:
            payload: Unframed MTProto packet bytes, bounded by the configured
                maximum.
            quick_ack: Set the protocol quick-ACK-request bit where the chosen
                transport mode permits it.

        Returns:
            Wire-ready framing bytes. Padded intermediate frames include zero to fifteen random transport-padding bytes. Each full frame consumes the next outbound TCP sequence number.

        Raises:
            TransportError: If the payload is oversized or violates the mode's
                alignment or encoding limits.
        """
        return b"".join(self._encode_parts(payload, quick_ack))

    def _encode_parts(self, payload: bytes, quick_ack: bool) -> tuple[bytes, ...]:
        """Build a wire frame while preserving the original immutable packet for vectored writes

        Args:
            payload: Unframed MTProto packet to validate and transmit.
            quick_ack: Whether to set a supported transport quick-ACK request flag.
        """
        payload = bytes(payload)
        length = len(payload)
        if length > self._max_payload_size:
            raise TransportError("transport payload exceeds configured maximum")
        if not length or length % 4:
            raise TransportError("transport payload length must be positive and divisible by 4")
        if self._mode == "tcp_abridged":
            words = length // 4
            if words > 0xFFFFFF:
                raise TransportError("tcp abridged payload is too large")
            flag = 0x80 if quick_ack else 0
            if words < _ABRIDGED_LONG_MARKER:
                return (words | flag).to_bytes(1, "little"), payload
            header = (words << 8) | _ABRIDGED_LONG_MARKER | flag
            return header.to_bytes(4, "little"), payload
        if self._mode == "tcp_full":
            if quick_ack:
                raise TransportError("tcp_full does not support quick ACKs")
            length += _FULL_OVERHEAD
            if length > 0xFFFFFFFF:
                raise TransportError("tcp full payload is too large")
            prefix = struct.pack("<II", length, self._send_seq_no)
            checksum = zlib.crc32(payload, zlib.crc32(prefix))
            parts = (prefix, payload, checksum.to_bytes(4, "little"))
            self._send_seq_no = (self._send_seq_no + 1) & 0xFFFFFFFF
            return parts
        padding = b""
        if self._mode == "tcp_padded_intermediate":
            # The low four bits select a uniform length independently of the following padding bytes
            random = os.urandom(_MAX_TRANSPORT_PADDING + 1)
            padding = random[1 : 1 + (random[0] & _MAX_TRANSPORT_PADDING)]
            length += len(padding)
        if length > 0x7FFFFFFF:
            raise TransportError("tcp intermediate payload is too large")
        prefix = (length | (_QUICK_ACK_MASK if quick_ack else 0)).to_bytes(4, "little")
        return (prefix, payload, padding) if padding else (prefix, payload)

    def feed_data(self, data: bytes | bytearray | memoryview) -> tuple[FrameEvent, ...]:
        """Consume an arbitrary transport fragment and drain complete events.

        Incomplete trailing bytes remain buffered for the next call, so callers
        may pass ordinary socket-read fragments without preserving boundaries.

        Args:
            data: Newly received wire bytes.

        Returns:
            Every complete payload, quick-ACK or transport-error event decoded
            from the accumulated input, in wire order.

        Raises:
            ProtocolValidationError: If an inbound header or frame is malformed or exceeds the configured size bound.
        """
        return cast("tuple[FrameEvent, ...]", self._feed(data, raw=False))

    def feed_transport_data(
        self, data: bytes | bytearray | memoryview
    ) -> tuple[bytes | QuickAckFrame | TransportErrorFrame, ...]:
        """Decode client events without allocating a wrapper around every payload

        Args:
            data: Incoming wire bytes, possibly ending mid-frame.
        """
        return cast("tuple[bytes | QuickAckFrame | TransportErrorFrame, ...]", self._feed(data, raw=True))

    def _feed(self, data: bytes | bytearray | memoryview, *, raw: bool) -> tuple[bytes | FrameEvent, ...]:
        """Decode complete frames in place and save only an unfinished frame for the next call

        Args:
            data: Wire bytes to consume, in order.
            raw: Return payload bytes directly for client transports that discard request flags.
        """
        if not data:
            return ()
        if type(data) is not bytes:
            data = bytes(data)
        events: list[bytes | FrameEvent] = []
        offset = 0
        buffer = self._buffer
        while offset < len(data):
            if buffer is not None:
                # Read up to the next header or body boundary, leaving subsequent frames in the original input
                take = min(self._required - buffer.tell(), len(data) - offset)
                if take == len(data):
                    buffer.write(data)
                else:
                    buffer.write(memoryview(data)[offset : offset + take])
                offset += take
                if buffer.tell() < self._required:
                    break
                source = buffer.getvalue()
                start = 0
            else:
                source = data
                start = offset
            if self._mode == "tcp_abridged":
                event, length = self._parse_abridged(source, start, raw)
            elif self._mode == "tcp_full":
                event, length = self._parse_full(source, start, raw)
            else:
                event, length = self._parse_intermediate(source, start, raw)
            if event is None:
                self._required = length
                if buffer is None:
                    self._buffer = io.BytesIO()
                    self._buffer.write(data if offset == 0 else memoryview(data)[offset:])
                    break
            else:
                events.append(event)
                if buffer is not None:
                    buffer = self._buffer = None
                else:
                    offset += length
        return tuple(events)

    def _parse_abridged(self, data: bytes, start: int, raw: bool) -> tuple[bytes | FrameEvent | None, int]:
        """Decode an abridged frame or report the total bytes required for the next field

        Args:
            data: Received bytes containing the beginning of a frame.
            start: Offset of the first frame header byte.
            raw: Return complete payloads as bytes without their quick-ACK request flag.
        """
        available = len(data) - start
        first = data[start]
        quick_ack_requested = bool(first & 0x80)
        if quick_ack_requested:
            if not self._server_side:
                if available < 4:
                    return None, 4
                return QuickAckFrame(struct.unpack_from(">I", data, start)[0]), 4
            first &= 0x7F
        if first < _ABRIDGED_LONG_MARKER:
            header_length = 1
            payload_length = first * 4
        else:
            if available < 4:
                return None, 4
            header_length = 4
            length_words = struct.unpack_from("<I", data, start)[0] >> 8
            if length_words < _ABRIDGED_LONG_MARKER:
                raise ProtocolValidationError(
                    "transport_framing", context={"detail": "noncanonical tcp abridged length"}
                )
            payload_length = length_words * 4
        self._validate_frame_length(payload_length, padded=False)
        frame_length = header_length + payload_length
        if available < frame_length:
            return None, frame_length
        return self._payload_event(
            data, start + header_length, start + frame_length, raw, quick_ack_requested
        ), frame_length

    def _parse_intermediate(self, data: bytes, start: int, raw: bool) -> tuple[bytes | FrameEvent | None, int]:
        """Decode an intermediate frame or report how many bytes are needed to proceed

        Args:
            data: Received bytes containing the beginning of a frame.
            start: Offset of the intermediate length word.
            raw: Return complete payloads as bytes without their quick-ACK request flag.
        """
        available = len(data) - start
        if available < 4:
            return None, 4
        padded = self._mode == "tcp_padded_intermediate"
        payload_length = struct.unpack_from("<I", data, start)[0]
        quick_ack_requested = bool(payload_length & _QUICK_ACK_MASK)
        if quick_ack_requested:
            if not self._server_side:
                if padded:
                    raise ProtocolValidationError("transport_framing", context={"detail": "tcp padded intermediate server frame has the quick-ACK request bit set"})  # fmt: skip
                return QuickAckFrame(payload_length), 4
            payload_length &= ~_QUICK_ACK_MASK
        self._validate_frame_length(payload_length, padded=padded)
        frame_length = 4 + payload_length
        if available < frame_length:
            return None, frame_length
        return self._payload_event(data, start + 4, start + frame_length, raw, quick_ack_requested), frame_length

    def _parse_full(self, data: bytes, start: int, raw: bool) -> tuple[bytes | FrameEvent | None, int]:
        """Check length and sequence as soon as available, then CRC32 before delivering the full payload

        Args:
            data: Received bytes containing the beginning of a frame.
            start: Offset of the full frame's length word.
            raw: Return complete payloads as bytes without a payload wrapper.
        """
        available = len(data) - start
        if available < 4:
            return None, 4
        length = struct.unpack_from("<I", data, start)[0]
        self._validate_frame_length(length - _FULL_OVERHEAD, padded=False)
        if available < 8:
            return None, 8
        if struct.unpack_from("<I", data, start + 4)[0] != self._recv_seq_no:
            raise ProtocolValidationError("transport_framing", context={"detail": "invalid tcp full sequence number"})
        if available < length:
            return None, length
        crc_offset = start + length - 4
        checksum = struct.unpack_from("<I", data, crc_offset)[0]
        if zlib.crc32(memoryview(data)[start:crc_offset]) != checksum:
            raise ProtocolValidationError("transport_framing", context={"detail": "invalid tcp full CRC32"})
        event = self._payload_event(data, start + 8, crc_offset, raw, False)
        self._recv_seq_no = (self._recv_seq_no + 1) & 0xFFFFFFFF
        return event, length

    def _payload_event(
        self, data: bytes, start: int, end: int, raw: bool, quick_ack_requested: bool
    ) -> bytes | FrameEvent:
        """Classify a complete frame before copying just the application payload

        Args:
            data: Received bytes containing the complete frame.
            start: First payload byte after the transport header.
            end: Exclusive end of the body including any transport padding.
            raw: Return application bytes directly when the client needs no request metadata.
            quick_ack_requested: Server-side request flag carried through to the payload event.
        """
        length = end - start
        if self._mode == "tcp_padded_intermediate":
            if 4 <= length <= 4 + _MAX_TRANSPORT_PADDING:
                if data.startswith(_PADDED_QUICK_ACK_MARKER, start, end):
                    if self._server_side or not 8 <= length <= 16 or not data[start + 7] & 0x80:
                        raise ProtocolValidationError(
                            "transport_framing", context={"detail": "invalid padded intermediate quick ACK"}
                        )
                    return QuickAckFrame(struct.unpack_from("<I", data, start + 4)[0])
                code = struct.unpack_from("<i", data, start)[0]
                if code < 0:
                    return TransportErrorFrame(code)
            end = _padded_packet_end(data, start, end, self._max_payload_size)
        elif length == 4:
            code = struct.unpack_from("<i", data, start)[0]
            if code < 0:
                return TransportErrorFrame(code)
        payload = data[start:end]
        return payload if raw else PayloadFrame(payload, quick_ack_requested)

    def _validate_frame_length(self, payload_length: int, *, padded: bool) -> None:
        """Reject a declared wire payload length above the configured allowance.

        Args:
            payload_length: Length declared by the frame header, in bytes.
            padded: Whether up to fifteen transport-padding bytes are allowed.
        """
        maximum = self._max_payload_size + (_MAX_TRANSPORT_PADDING if padded else 0)
        if payload_length > maximum:
            raise ProtocolValidationError("transport_framing", context={"detail": "transport frame length exceeds configured maximum"})  # fmt: skip
        if payload_length < 4 or (not padded and payload_length % 4):
            raise ProtocolValidationError("transport_framing", context={"detail": "invalid transport frame length"})


def _strip_padded_intermediate_padding(payload: bytes, max_payload_size: int) -> bytes:
    """Recover the MTProto packet boundary from padded-intermediate data.

    Args:
        payload: Full length-prefixed frame body including random transport pad.
        max_payload_size: Maximum permitted packet size after padding removal.
    """
    return payload[: _padded_packet_end(payload, 0, len(payload), max_payload_size)]


def _padded_packet_end(data: bytes, start: int, end: int, max_payload_size: int) -> int:
    """Locate the MTProto boundary within a complete padded frame without copying its payload

    Args:
        data: Wire bytes containing the complete frame.
        start: First byte of its wrapped MTProto packet.
        end: Exclusive end including random transport padding.
        max_payload_size: Upper bound on the unpadded packet size.
    """
    length = end - start
    if length >= 20 and data.startswith(b"\x00" * 8, start, end):
        body_length = struct.unpack_from("<i", data, start + 16)[0]
        packet_length = 20 + body_length
        if body_length < 0 or body_length % 4 or packet_length > length:
            raise ProtocolValidationError("transport_framing", context={"detail": "invalid unencrypted MTProto payload in padded intermediate frame"})  # fmt: skip
    else:
        packet_length = length - ((length - 8) % 16)
        if packet_length < 40:
            raise ProtocolValidationError("transport_framing", context={"detail": "invalid encrypted MTProto payload in padded intermediate frame"})  # fmt: skip
    # Plain handshake replies can include more filler before the transport suffix, use their declared body end
    if packet_length > max_payload_size:
        raise ProtocolValidationError("transport_framing", context={"detail": "transport payload exceeds configured maximum"})  # fmt: skip
    return start + packet_length


class _NativeTransportCodec(Protocol):
    """Structural contract implemented by the optional Rust frame pump."""

    def encode_packet(self, payload: bytes, quick_ack: bool = False) -> bytes:
        """Encode one packet using the extension's positional quick-ACK argument.

        Args:
            payload: Unframed packet bytes for the native codec to encode.
            quick_ack: Whether the extension should request a quick ACK.
        """
        ...

    def feed_data(self, data: bytes | bytearray | memoryview) -> list[tuple[int, bytes, int, bool]]:
        """Return extension event tuples for server-neutral framing input.

        Args:
            data: Newly received bytes to append to native framing state.
        """
        ...

    def feed_transport_data(self, data: bytes | bytearray | memoryview) -> list[bytes | int]:
        """Return extension client-side payload or integer transport events.

        Args:
            data: Newly received client-side transport bytes.
        """
        ...


class NativeFrameCodec:
    """Typed adapter around the bundled Rust frame pump."""

    __slots__ = ("_codec",)

    def __init__(self, mode: TransportMode | str, *, max_payload_size: int, server_side: bool = False) -> None:
        """Create a typed adapter around the installed native codec.

        Args:
            mode: MTProto TCP framing mode passed to the native implementation.
            max_payload_size: Maximum decoded MTProto payload size in bytes.
            server_side: Interpret peer quick-ACK request flags as server-side
                input.

        Raises:
            ValueError: If ``mode`` or ``max_payload_size`` violates the same
                framing contract enforced by the pure-Python codec.
            RuntimeError: If the native capability is unavailable or disappears
                between capability detection and codec construction.
        """
        codec_type = _native_codec_type()
        if codec_type is None:
            raise RuntimeError("native transport frame codec is unavailable")
        self._codec = cast(_NativeTransportCodec, codec_type(mode, max_payload_size, server_side))

    def encode_packet(self, payload: bytes, *, quick_ack: bool = False) -> bytes:
        """Return native-encoded framing, normalizing validation errors.

        Args:
            payload: Unframed MTProto packet bytes to encode.
            quick_ack: Whether to request a mode-supported quick ACK.

        Raises:
            TransportError: If the backend rejects the same payload/framing
                validity rules as the Python codec.
        """
        try:
            return self._codec.encode_packet(payload, quick_ack)
        except ValueError as exc:
            raise TransportError(str(exc)) from exc

    def _encode_parts(self, payload: bytes, quick_ack: bool) -> tuple[bytes, ...]:
        """Build native framing bytes around an immutable packet without copying its body

        Args:
            payload: Unframed MTProto packet to send as the middle part.
            quick_ack: Whether to request an early transport acknowledgement.
        """
        encode_envelope = getattr(self._codec, "encode_envelope", None)
        if encode_envelope is None:
            return (self.encode_packet(payload, quick_ack=quick_ack),)
        try:
            prefix, trailer = encode_envelope(payload, quick_ack)
        except ValueError as exc:
            raise TransportError(str(exc)) from exc
        return (prefix, payload, trailer) if trailer else (prefix, payload)

    def feed_data(self, data: bytes | bytearray | memoryview) -> tuple[FrameEvent, ...]:
        """Decode native frame-pump events into the portable event types.

        Args:
            data: Transport bytes that may contain any number of partial frames.

        Raises:
            ProtocolValidationError: If the backend rejects invalid inbound framing under the
                same rules as the Python codec.
            RuntimeError: If the backend emits an unknown event kind.
        """
        events: list[FrameEvent] = []
        try:
            native_events = self._codec.feed_data(data if isinstance(data, bytes) else bytes(data))
        except ValueError as exc:
            raise ProtocolValidationError("transport_framing", context={"detail": str(exc)}) from exc
        for kind, payload, value, quick_ack_requested in native_events:
            if kind == 0:
                events.append(PayloadFrame(payload, quick_ack_requested))
            elif kind == 1:
                events.append(QuickAckFrame(value))
            elif kind == 2:
                events.append(TransportErrorFrame(value))
            else:
                raise RuntimeError(f"native transport codec returned unknown event kind {kind}")
        return tuple(events)

    def feed_transport_data(
        self, data: bytes | bytearray | memoryview
    ) -> tuple[bytes | QuickAckFrame | TransportErrorFrame, ...]:
        """Decode native client-side transport events without payload wrappers.

        Args:
            data: Client-side transport bytes that may end in an incomplete
                frame.

        Raises:
            ProtocolValidationError: If the backend rejects invalid inbound framing under the
                same rules as the Python codec.
        """
        try:
            native_events = self._codec.feed_transport_data(data if isinstance(data, bytes) else bytes(data))
        except ValueError as exc:
            raise ProtocolValidationError("transport_framing", context={"detail": str(exc)}) from exc
        events: list[bytes | QuickAckFrame | TransportErrorFrame] = []
        for event in native_events:
            if isinstance(event, bytes):
                events.append(event)
            elif event >= 0:
                events.append(QuickAckFrame(event))
            else:
                events.append(TransportErrorFrame(event))
        return tuple(events)


def native_transport_available() -> bool:
    """Return whether the imported native module exposes ``TransportCodec``.

    Merely importing ``miniproto._native`` is insufficient: this is true only
    when that import succeeds and provides the codec capability required here.
    """
    return _native_codec_type() is not None


def create_frame_codec(
    mode: TransportMode | str, *, max_payload_size: int, server_side: bool = False
) -> TransportFrameCodec:
    """Select the native TCP framing codec when available, otherwise the Python codec.

    Args:
        mode: Requested TCP transport mode.
        max_payload_size: Maximum permitted unframed MTProto payload size.
        server_side: Whether decoding models traffic received by a server.

    Returns:
        The native adapter when its extension is available; otherwise the
        behavior-equivalent pure-Python incremental codec.

    Raises:
        ValueError: If the selected codec rejects the mode or payload bound.
        OverflowError: If a native payload bound cannot fit the platform's unsigned size type.
        RuntimeError: If the native extension is found but cannot initialize.
    """
    if native_transport_available():
        return NativeFrameCodec(mode, max_payload_size=max_payload_size, server_side=server_side)
    return PythonFrameCodec(mode, max_payload_size=max_payload_size, server_side=server_side)


def _native_codec_type():
    """Return the optional native codec class, suppressing import failures."""
    try:
        native = import_module("miniproto._native")
    except Exception:
        return None
    return getattr(native, "TransportCodec", None)


__all__ = [
    "FrameEvent",
    "NativeFrameCodec",
    "PayloadFrame",
    "PythonFrameCodec",
    "QuickAckFrame",
    "TransportErrorFrame",
    "TransportFrameCodec",
    "create_frame_codec",
    "native_transport_available",
]
