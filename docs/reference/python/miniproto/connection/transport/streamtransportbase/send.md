---
title: "miniproto.connection.transport.StreamTransportBase.send"
description: "Frame and write one MTProto packet."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.transport.StreamTransportBase.send"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L592"
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.StreamTransportBase.send()`

```python
send(payload: bytes, *, quick_ack: bool = False) -> None
```

Frame and write one MTProto packet.

**Parameters:**

- **payload** (<code>bytes</code>) – Unframed packet bytes no larger than `max_payload_size`.
- **quick_ack** (<code>bool</code>) – Request Telegram's early transport acknowledgement when
the selected framing mode supports it; it does not wait for one.

**Raises:**

- <code>[TransportClosed](/reference/python/miniproto/connection/transport/transportclosed/)</code> – If the transport is disconnected or closing.
- <code>[TransportTimeout](/reference/python/miniproto/connection/transport/transporttimeout/)</code> – If write backpressure does not drain before
`write_timeout`.
- <code>[TransportError](/reference/python/miniproto/connection/transport/transporterror/)</code> – If the payload is oversized or stream I/O fails.
