# miniproto.connection.transport.Transport

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transport/

## `miniproto.connection.transport.Transport`

Bases: <code>Protocol</code>

Asynchronous MTProto framed-byte transport contract.

Implementations are lifecycle-managed: callers connect before I/O and close
when finished. A received quick ACK is transport metadata, not an RPC reply.

## Public members

- [`connect()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transport/connect.md) — Open the underlying stream and initialize framing state.
- [`send()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transport/send.md) — Frame and send a payload, optionally requesting a quick acknowledgement.
- [`recv()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transport/recv.md) — Return the next payload or quick acknowledgement in wire order.
- [`close()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/transport/close.md) — Close the stream and release any background connection resources.
