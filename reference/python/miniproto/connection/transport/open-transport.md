# miniproto.connection.transport.open_transport()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/open-transport/

## `miniproto.connection.transport.open_transport()`

```python
open_transport(endpoint: ConnectionEndpoint, config: TransportConfig, *, connector: StreamConnector | None = None) -> Transport
```

Construct, connect and return the transport matching `config.mode`.

**Parameters:**

- **endpoint** (<code>[ConnectionEndpoint](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/connectionendpoint.md)</code>) – Remote MTProto destination.
- **config** (<code>[TransportConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/transportconfig.md)</code>) – Framing, timeout, proxy and reconnection transport settings.
- **connector** (<code>[StreamConnector](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamconnector.md) | None</code>) – Optional stream factory for custom networking or tests. It
defaults to :func:`default_stream_connector`.

**Returns:**

- <code>[Transport](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transport.md)</code> – A connected TCP or WebSocket transport using the selected framing, or an HTTP transport using POST boundaries.

**Raises:**

- <code>ValueError</code> – If `config.mode` is not a supported transport mode.
- <code>[TransportTimeout](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporttimeout.md)</code> – If connection setup exceeds its configured deadline.
- <code>[TransportError](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md)</code> – If opening the stream or proxy tunnel fails.
