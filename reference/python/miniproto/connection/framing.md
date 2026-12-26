# miniproto.connection.framing

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/

## `miniproto.connection.framing`

Stateful MTProto TCP transport framing.

The codec is deliberately independent from sockets: callers may feed arbitrary
fragments and every complete frame is drained before another read is needed.

## Classes

- [`PayloadFrame`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/payloadframe.md) — A decoded MTProto transport payload.
- [`QuickAckFrame`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/quickackframe.md) — A transport-level quick acknowledgement emitted by Telegram.
- [`TransportErrorFrame`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/transporterrorframe.md) — A negative MTProto transport error code decoded from a frame.
- [`TransportFrameCodec`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/transportframecodec.md) — Incrementally encode and decode one MTProto TCP framing mode.
- [`PythonFrameCodec`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/pythonframecodec.md) — Pure-Python incremental encoder/decoder for Telegram TCP transports.
- [`NativeFrameCodec`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/nativeframecodec.md) — Typed adapter around the bundled Rust frame pump.

## Types and constants

- [`FrameEvent`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/frameevent.md) — Public attribute `miniproto.connection.framing.FrameEvent`.

## Functions

- [`native_transport_available()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/native-transport-available.md) — Return whether the imported native module exposes `TransportCodec`.
- [`create_frame_codec()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/create-frame-codec.md) — Select the native TCP framing codec when available, otherwise the Python codec.
