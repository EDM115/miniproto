---
title: "miniproto.connection.websocket.upgrade_websocket"
description: "Upgrade an established TCP or TLS stream to Telegram's binary WebSocket transport"
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.websocket.upgrade_websocket"
source_path: "src/miniproto/connection/websocket.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/websocket.py#L39"
module: "miniproto.connection.websocket"
---

## `miniproto.connection.websocket.upgrade_websocket()`

```python
upgrade_websocket(reader: asyncio.StreamReader, writer: asyncio.StreamWriter, *, host: str, path: str, config: TransportConfig) -> StreamPair
```

Upgrade an established TCP or TLS stream to Telegram's binary WebSocket transport

**Parameters:**

- **reader** (<code>StreamReader</code>) – Readable side of the connected socket or tunnel.
- **writer** (<code>StreamWriter</code>) – Writable side of the same stream. The caller closes it if the upgrade fails.
- **host** (<code>str</code>) – WebSocket HTTP authority, including a non-default port if applicable.
- **path** (<code>str</code>) – Telegram WebSocket request target, including the test suffix where applicable.
- **config** (<code>[TransportConfig](/reference/python/miniproto/config/transportconfig/)</code>) – Connection and write deadlines. The outer MTProto decoder enforces the application payload limit.

**Returns:**

- <code>[StreamPair](/reference/python/miniproto/connection/transport/streampair/)</code> – An asyncio-compatible byte stream pair. Close and await the writer to release the receive task.

**Raises:**

- <code>[TransportTimeout](/reference/python/miniproto/connection/transport/transporttimeout/)</code> – If the opening handshake exceeds the connection deadline.
- <code>[TransportError](/reference/python/miniproto/connection/transport/transporterror/)</code> – If the optional WebSocket dependency is unavailable or the upgrade fails.
