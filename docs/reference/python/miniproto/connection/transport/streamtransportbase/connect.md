---
title: "miniproto.connection.transport.StreamTransportBase.connect"
description: "Open the stream, reset framing, start deadline monitoring and handshake."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.transport.StreamTransportBase.connect"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L514"
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.StreamTransportBase.connect()`

```python
connect() -> None
```

Open the stream, reset framing, start deadline monitoring and handshake.

This is idempotent while a writer remains connected. Reconnection clears
any partial frame state and replaces the watchdog task.

**Raises:**

- <code>[TransportTimeout](/reference/python/miniproto/connection/transport/transporttimeout/)</code> – If the connector or initial framing handshake times out.
- <code>[TransportError](/reference/python/miniproto/connection/transport/transporterror/)</code> – If stream or proxy setup fails.
