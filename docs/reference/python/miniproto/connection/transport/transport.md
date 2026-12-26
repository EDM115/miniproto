---
title: "miniproto.connection.transport.Transport"
description: "Asynchronous MTProto framed-byte transport contract."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.connection.transport.Transport"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L112"
aliases: ["miniproto.connection.Transport"]
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.Transport`

Bases: <code>Protocol</code>

Asynchronous MTProto framed-byte transport contract.

Implementations are lifecycle-managed: callers connect before I/O and close
when finished. A received quick ACK is transport metadata, not an RPC reply.

## Public members

- [`connect()`](/reference/python/miniproto/connection/transport/transport/connect/) — Open the underlying stream and initialize framing state.
- [`send()`](/reference/python/miniproto/connection/transport/transport/send/) — Frame and send a payload, optionally requesting a quick acknowledgement.
- [`recv()`](/reference/python/miniproto/connection/transport/transport/recv/) — Return the next payload or quick acknowledgement in wire order.
- [`close()`](/reference/python/miniproto/connection/transport/transport/close/) — Close the stream and release any background connection resources.
