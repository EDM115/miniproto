---
title: "miniproto.connection.transport.StreamTransportBase.encode_packet"
description: "Encode one payload through the current codec without performing I/O."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.transport.StreamTransportBase.encode_packet"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L840"
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.StreamTransportBase.encode_packet()`

```python
encode_packet(payload: bytes, *, quick_ack: bool = False) -> bytes
```

Encode one payload through the current codec without performing I/O.

**Parameters:**

- **payload** (<code>bytes</code>) – Unframed MTProto packet bytes to encode.
- **quick_ack** (<code>bool</code>) – Whether to request a mode-supported quick ACK.
