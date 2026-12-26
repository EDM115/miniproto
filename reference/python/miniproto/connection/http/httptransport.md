# miniproto.connection.http.HttpTransport

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/http/httptransport/

## `miniproto.connection.http.HttpTransport`

```python
HttpTransport(endpoint: ConnectionEndpoint, config: TransportConfig, *, connector: StreamConnector | None = None) -> None
```

Send raw MTProto envelopes through an independent pool of HTTP or HTTPS keepalive streams.

A POST's response can carry any message for the session, including another request's reply. One receiver consumes all completed payloads. The sender supplies encrypted long polls separately.

Configure HTTP delivery without opening a socket or importing optional dependencies

**Parameters:**

- **endpoint** (<code>[ConnectionEndpoint](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/connectionendpoint.md)</code>) – Telegram datacenter destination or explicit web address.
- **config** (<code>[TransportConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/transportconfig.md)</code>) – HTTP or HTTPS selection, proxy, payload limit and I/O deadlines.
- **connector** (<code>[StreamConnector](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamconnector.md) | None</code>) – Optional custom TCP stream factory before TLS.

## Public members

- [`connect()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/http/httptransport/connect.md) — Open the first regular socket, deferring additional connections until they are needed
- [`send()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/http/httptransport/send.md) — Write a POST and leave its response to the session receiver
- [`send_http_wait()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/http/httptransport/send-http-wait.md) — Block on a dedicated long poll and deliver its response or failure through recv
- [`recv()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/http/httptransport/recv.md) — Return the next nonempty response payload or raise the corresponding exchange failure
- [`close()`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/http/httptransport/close.md) — Abort all sockets and wake blocked callers, discarding this generation's queued results
