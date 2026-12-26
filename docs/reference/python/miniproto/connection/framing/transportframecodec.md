---
title: "miniproto.connection.framing.TransportFrameCodec"
description: "Incrementally encode and decode one MTProto TCP framing mode."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.connection.framing.TransportFrameCodec"
source_path: "src/miniproto/connection/framing.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/framing.py#L70"
module: "miniproto.connection.framing"
---

## `miniproto.connection.framing.TransportFrameCodec`

Bases: <code>Protocol</code>

Incrementally encode and decode one MTProto TCP framing mode.

## Public members

- [`encode_packet()`](/reference/python/miniproto/connection/framing/transportframecodec/encode-packet/) — Frame a bounded payload, optionally marking it for a quick ACK.
- [`feed_data()`](/reference/python/miniproto/connection/framing/transportframecodec/feed-data/) — Consume a byte fragment and return every complete decoded event.
