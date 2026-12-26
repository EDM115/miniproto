# miniproto.connection.transport.default_stream_connector()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/default-stream-connector/

## `miniproto.connection.transport.default_stream_connector()`

```python
default_stream_connector(endpoint: ConnectionEndpoint, config: TransportConfig) -> StreamPair
```

Open the configured direct or proxied TCP stream.

**Parameters:**

- **endpoint** (<code>[ConnectionEndpoint](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/connectionendpoint.md)</code>) – Remote MTProto host and port.
- **config** (<code>[TransportConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/transportconfig.md)</code>) – Transport settings; `connect_timeout` bounds the complete
socket/proxy operation and `proxy` selects direct, HTTP CONNECT,
or SOCKS5 connection setup.

**Returns:**

- <code>[StreamPair](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streampair.md)</code> – The connected asyncio reader/writer pair. The caller owns closing it.

**Raises:**

- <code>[TransportTimeout](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporttimeout.md)</code> – If connection setup exceeds `connect_timeout`.
- <code>[TransportError](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md)</code> – If socket setup fails or proxy negotiation rejects the
target.
