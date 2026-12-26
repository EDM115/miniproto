---
title: "miniproto.connection.framing"
description: "Stateful MTProto TCP transport framing."
generated: true
editUrl: false
language: "python"
kind: "module"
qualified_name: "miniproto.connection.framing"
source_path: "src/miniproto/connection/framing.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/framing.py"
module: "miniproto.connection.framing"
---

## `miniproto.connection.framing`

Stateful MTProto TCP transport framing.

The codec is deliberately independent from sockets: callers may feed arbitrary
fragments and every complete frame is drained before another read is needed.

## Classes

- [`PayloadFrame`](./payloadframe/) — A decoded MTProto transport payload.
- [`QuickAckFrame`](./quickackframe/) — A transport-level quick acknowledgement emitted by Telegram.
- [`TransportErrorFrame`](./transporterrorframe/) — A negative MTProto transport error code decoded from a frame.
- [`TransportFrameCodec`](./transportframecodec/) — Incrementally encode and decode one MTProto TCP framing mode.
- [`PythonFrameCodec`](./pythonframecodec/) — Pure-Python incremental encoder/decoder for Telegram TCP transports.
- [`NativeFrameCodec`](./nativeframecodec/) — Typed adapter around the bundled Rust frame pump.

## Types and constants

- [`FrameEvent`](./frameevent/) — Public attribute `miniproto.connection.framing.FrameEvent`.

## Functions

- [`native_transport_available()`](./native-transport-available/) — Return whether the imported native module exposes `TransportCodec`.
- [`create_frame_codec()`](./create-frame-codec/) — Select the native TCP framing codec when available, otherwise the Python codec.
