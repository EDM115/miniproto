---
title: "miniproto.connection.transport.StreamTransportBase.read_packet"
description: "Read events until a payload arrives, raising decoded error frames."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.transport.StreamTransportBase.read_packet"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L881"
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.StreamTransportBase.read_packet()`

```python
read_packet(reader: asyncio.StreamReader) -> bytes
```

Read events until a payload arrives, raising decoded error frames.

**Parameters:**

- **reader** (<code>StreamReader</code>) – Sole-owner stream reader containing framed peer bytes.

<details class="notes" open markdown="1">
<summary>Notes</summary>

This inherits :meth:`read_event`'s single-reader ownership rule.

</details>
