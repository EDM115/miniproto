# miniproto.connection.transport.StreamTransportBase.connect()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/connect/

## `miniproto.connection.transport.StreamTransportBase.connect()`

```python
connect() -> None
```

Open the stream, reset framing, start deadline monitoring and handshake.

This is idempotent while a writer remains connected. Reconnection clears
any partial frame state and replaces the watchdog task.

**Raises:**

- <code>[TransportTimeout](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporttimeout.md)</code> – If the connector or initial framing handshake times out.
- <code>[TransportError](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transporterror.md)</code> – If stream or proxy setup fails.
