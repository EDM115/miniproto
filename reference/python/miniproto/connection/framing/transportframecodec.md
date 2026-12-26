# miniproto.connection.framing.TransportFrameCodec

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/transportframecodec/

## `miniproto.connection.framing.TransportFrameCodec`

Bases: <code>Protocol</code>

Incrementally encode and decode one MTProto TCP framing mode.

## Public members

- [`encode_packet()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/transportframecodec/encode-packet.md) — Frame a bounded payload, optionally marking it for a quick ACK.
- [`feed_data()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/framing/transportframecodec/feed-data.md) — Consume a byte fragment and return every complete decoded event.
