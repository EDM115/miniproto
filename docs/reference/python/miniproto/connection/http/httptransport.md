---
title: "miniproto.connection.http.HttpTransport"
description: "Send raw MTProto envelopes through an independent pool of HTTP or HTTPS keepalive streams."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.connection.http.HttpTransport"
source_path: "src/miniproto/connection/http.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/http.py#L203"
module: "miniproto.connection.http"
---

## `miniproto.connection.http.HttpTransport`

```python
HttpTransport(endpoint: ConnectionEndpoint, config: TransportConfig, *, connector: StreamConnector | None = None) -> None
```

Send raw MTProto envelopes through an independent pool of HTTP or HTTPS keepalive streams.

A POST's response can carry any message for the session, including another request's reply. One receiver consumes all completed payloads. The sender supplies encrypted long polls separately.

Configure HTTP delivery without opening a socket or importing optional dependencies

**Parameters:**

- **endpoint** (<code>[ConnectionEndpoint](/reference/python/miniproto/connection/transport/connectionendpoint/)</code>) – Telegram datacenter destination or explicit web address.
- **config** (<code>[TransportConfig](/reference/python/miniproto/config/transportconfig/)</code>) – HTTP or HTTPS selection, proxy, payload limit and I/O deadlines.
- **connector** (<code>[StreamConnector](/reference/python/miniproto/connection/transport/streamconnector/) | None</code>) – Optional custom TCP stream factory before TLS.

## Public members

- [`connect()`](/reference/python/miniproto/connection/http/httptransport/connect/) — Open the first regular socket, deferring additional connections until they are needed
- [`send()`](/reference/python/miniproto/connection/http/httptransport/send/) — Write a POST and leave its response to the session receiver
- [`send_http_wait()`](/reference/python/miniproto/connection/http/httptransport/send-http-wait/) — Block on a dedicated long poll and deliver its response or failure through recv
- [`recv()`](/reference/python/miniproto/connection/http/httptransport/recv/) — Return the next nonempty response payload or raise the corresponding exchange failure
- [`close()`](/reference/python/miniproto/connection/http/httptransport/close/) — Abort all sockets and wake blocked callers, discarding this generation's queued results
