# miniproto.connection.websocket.upgrade_websocket()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/websocket/upgrade-websocket/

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
- **config** (<code>[TransportConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/transportconfig.md)</code>) – Connection and write deadlines. The outer MTProto decoder enforces the application payload limit.

**Returns:**

- <code>[StreamPair](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streampair.md)</code> – An asyncio-compatible byte stream pair. Close and await the writer to release the receive task.

**Raises:**

- <code>[TransportTimeout](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporttimeout.md)</code> – If the opening handshake exceeds the connection deadline.
- <code>[TransportError](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md)</code> – If the optional WebSocket dependency is unavailable or the upgrade fails.
