---
title: "miniproto.connection.transport.default_stream_connector"
description: "Open the configured direct or proxied TCP stream."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.transport.default_stream_connector"
source_path: "src/miniproto/connection/transport.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/transport.py#L165"
module: "miniproto.connection.transport"
---

## `miniproto.connection.transport.default_stream_connector()`

```python
default_stream_connector(endpoint: ConnectionEndpoint, config: TransportConfig) -> StreamPair
```

Open the configured direct or proxied TCP stream.

**Parameters:**

- **endpoint** (<code>[ConnectionEndpoint](/reference/python/miniproto/connection/transport/connectionendpoint/)</code>) – Remote MTProto host and port.
- **config** (<code>[TransportConfig](/reference/python/miniproto/config/transportconfig/)</code>) – Transport settings; `connect_timeout` bounds the complete
socket/proxy operation and `proxy` selects direct, HTTP CONNECT,
or SOCKS5 connection setup.

**Returns:**

- <code>[StreamPair](/reference/python/miniproto/connection/transport/streampair/)</code> – The connected asyncio reader/writer pair. The caller owns closing it.

**Raises:**

- <code>[TransportTimeout](/reference/python/miniproto/connection/transport/transporttimeout/)</code> – If connection setup exceeds `connect_timeout`.
- <code>[TransportError](/reference/python/miniproto/connection/transport/transporterror/)</code> – If socket setup fails or proxy negotiation rejects the
target.
