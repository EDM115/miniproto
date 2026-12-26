---
title: "miniproto.connection.transport.StreamTransportBase"
description: "Shared asyncio-stream implementation for framed MTProto TCP transports."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.connection.transport.StreamTransportBase"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L454"
module: "miniproto.connection.transport"
---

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

- **endpoint** (<code>[ConnectionEndpoint](/reference/python/miniproto/connection/transport/connectionendpoint/)</code>) – Remote TCP destination.
- **config** (<code>[TransportConfig](/reference/python/miniproto/config/transportconfig/)</code>) – Framing limits and connect/read/write deadlines.
- **connector** (<code>[StreamConnector](/reference/python/miniproto/connection/transport/streamconnector/) | None</code>) – Optional asynchronous stream factory. Defaults to the
direct/proxy connector.
- **server_side** (<code>bool</code>) – Decode incoming quick-ACK request flags as server-side
metadata instead of client receipts.

<details class="notes" open markdown="1">
<summary>Notes</summary>

No network I/O occurs until :meth:`connect`; a fresh codec is
created on every reconnection to discard partial previous framing.

</details>

## Public members

- [`connect()`](/reference/python/miniproto/connection/transport/streamtransportbase/connect/) — Open the stream, reset framing, start deadline monitoring and handshake.
- [`send()`](/reference/python/miniproto/connection/transport/streamtransportbase/send/) — Frame and write one MTProto packet.
- [`recv()`](/reference/python/miniproto/connection/transport/streamtransportbase/recv/) — Read and decode the next payload or quick-ACK event.
- [`close()`](/reference/python/miniproto/connection/transport/streamtransportbase/close/) — Idempotently stop the watchdog, clear framing state and close the stream.
- [`encode_packet()`](/reference/python/miniproto/connection/transport/streamtransportbase/encode-packet/) — Encode one payload through the current codec without performing I/O.
- [`read_event()`](/reference/python/miniproto/connection/transport/streamtransportbase/read-event/) — Read until one decoded frame event is available from the internal queue.
- [`read_packet()`](/reference/python/miniproto/connection/transport/streamtransportbase/read-packet/) — Read events until a payload arrives, raising decoded error frames.
