# miniproto.connection.framing.NativeFrameCodec

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/nativeframecodec/

## `miniproto.connection.framing.NativeFrameCodec`

```python
NativeFrameCodec(mode: TransportMode | str, *, max_payload_size: int, server_side: bool = False) -> None
```

Typed adapter around the bundled Rust frame pump.

Create a typed adapter around the installed native codec.

**Parameters:**

- **mode** (<code>[TransportMode](https://edm115.github.io/miniproto/reference/python/miniproto/config/transportmode.md) | str</code>) – MTProto TCP framing mode passed to the native implementation.
- **max_payload_size** (<code>int</code>) – Maximum decoded MTProto payload size in bytes.
- **server_side** (<code>bool</code>) – Interpret peer quick-ACK request flags as server-side
input.

**Raises:**

- <code>ValueError</code> – If `mode` or `max_payload_size` violates the same
framing contract enforced by the pure-Python codec.
- <code>RuntimeError</code> – If the native capability is unavailable or disappears
between capability detection and codec construction.

## Public members

- [`encode_packet()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/nativeframecodec/encode-packet.md) — Return native-encoded framing, normalizing validation errors.
- [`feed_data()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/nativeframecodec/feed-data.md) — Decode native frame-pump events into the portable event types.
- [`feed_transport_data()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/nativeframecodec/feed-transport-data.md) — Decode native client-side transport events without payload wrappers.
