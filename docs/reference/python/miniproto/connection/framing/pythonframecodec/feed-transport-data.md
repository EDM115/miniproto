---
title: "miniproto.connection.framing.PythonFrameCodec.feed_transport_data"
description: "Decode client events without allocating a wrapper around every payload"
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.framing.PythonFrameCodec.feed_transport_data"
source_path: "src/miniproto/connection/framing.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/framing.py#L201"
module: "miniproto.connection.framing"
---

## `miniproto.connection.framing.PythonFrameCodec.feed_transport_data()`

```python
feed_transport_data(data: bytes | bytearray | memoryview) -> tuple[bytes | QuickAckFrame | TransportErrorFrame, ...]
```

Decode client events without allocating a wrapper around every payload

**Parameters:**

- **data** (<code>bytes | bytearray | memoryview</code>) – Incoming wire bytes, possibly ending mid-frame.
