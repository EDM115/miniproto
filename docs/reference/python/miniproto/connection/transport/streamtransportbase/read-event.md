---
title: "miniproto.connection.transport.StreamTransportBase.read_event"
description: "Read until one decoded frame event is available from the internal queue."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.transport.StreamTransportBase.read_event"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L849"
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.StreamTransportBase.read_event()`

```python
read_event(reader: asyncio.StreamReader) -> bytes | FrameEvent
```

Read until one decoded frame event is available from the internal queue.

**Parameters:**

- **reader** (<code>StreamReader</code>) – Sole-owner stream reader supplying this transport's wire data.

<details class="notes" open markdown="1">
<summary>Notes</summary>

The caller must not read this `StreamReader` concurrently through
another `read_event`, `read_packet` or `recv` call; asyncio
rejects concurrent reads before framing can serialize them.

</details>
