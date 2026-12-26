---
title: "miniproto.connection.transport.open_transport"
description: "Construct, connect and return the transport matching ``config.mode``."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.transport.open_transport"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L399"
aliases: ["miniproto.connection.open_transport"]
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.open_transport()`

```python
open_transport(endpoint: ConnectionEndpoint, config: TransportConfig, *, connector: StreamConnector | None = None) -> Transport
```

Construct, connect and return the transport matching `config.mode`.

**Parameters:**

- **endpoint** (<code>[ConnectionEndpoint](/reference/python/miniproto/connection/transport/connectionendpoint/)</code>) – Remote MTProto destination.
- **config** (<code>[TransportConfig](/reference/python/miniproto/config/transportconfig/)</code>) – Framing, timeout, proxy and reconnection transport settings.
- **connector** (<code>[StreamConnector](/reference/python/miniproto/connection/transport/streamconnector/) | None</code>) – Optional stream factory for custom networking or tests. It
defaults to :func:`default_stream_connector`.

**Returns:**

- <code>[Transport](/reference/python/miniproto/connection/transport/transport/)</code> – A connected TCP or WebSocket transport using the selected framing, or an HTTP transport using POST boundaries.

**Raises:**

- <code>ValueError</code> – If `config.mode` is not a supported transport mode.
- <code>[TransportTimeout](/reference/python/miniproto/connection/transport/transporttimeout/)</code> – If connection setup exceeds its configured deadline.
- <code>[TransportError](/reference/python/miniproto/connection/transport/transporterror/)</code> – If opening the stream or proxy tunnel fails.
