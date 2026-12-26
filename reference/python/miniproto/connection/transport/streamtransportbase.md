# miniproto.connection.transport.StreamTransportBase

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/

## `miniproto.connection.transport.StreamTransportBase`

```python
StreamTransportBase(endpoint: ConnectionEndpoint, config: TransportConfig, *, connector: StreamConnector | None = None, server_side: bool = False) -> None
```

Shared asyncio-stream implementation for framed MTProto TCP transports.

Subclasses select the mode and optional initial handshake tag. The instance
owns one read-watchdog task while connected. Exactly one task must own
`recv`/`read_event`: `asyncio.StreamReader` rejects concurrent reads on
the same stream. Sends use asyncio's stream write ordering.

Configure a disconnected framed stream transport.

**Parameters:**

- **endpoint** (<code>[ConnectionEndpoint](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/connectionendpoint.md)</code>) – Remote TCP destination.
- **config** (<code>[TransportConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/transportconfig.md)</code>) – Framing limits and connect/read/write deadlines.
- **connector** (<code>[StreamConnector](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamconnector.md) | None</code>) – Optional asynchronous stream factory. Defaults to the
direct/proxy connector.
- **server_side** (<code>bool</code>) – Decode incoming quick-ACK request flags as server-side
metadata instead of client receipts.

<details class="notes" open markdown="1">
<summary>Notes</summary>

No network I/O occurs until :meth:`connect`; a fresh codec is
created on every reconnection to discard partial previous framing.

</details>

## Public members

- [`connect()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/connect.md) — Open the stream, reset framing, start deadline monitoring and handshake.
- [`send()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/send.md) — Frame and write one MTProto packet.
- [`recv()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/recv.md) — Read and decode the next payload or quick-ACK event.
- [`close()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/close.md) — Idempotently stop the watchdog, clear framing state and close the stream.
- [`encode_packet()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/encode-packet.md) — Encode one payload through the current codec without performing I/O.
- [`read_event()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/read-event.md) — Read until one decoded frame event is available from the internal queue.
- [`read_packet()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/read-packet.md) — Read events until a payload arrives, raising decoded error frames.
