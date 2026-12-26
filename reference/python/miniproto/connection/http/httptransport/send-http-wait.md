# miniproto.connection.http.HttpTransport.send_http_wait()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/http/httptransport/send-http-wait/

## `miniproto.connection.http.HttpTransport.send_http_wait()`

```python
send_http_wait(payload: bytes) -> None
```

Block on a dedicated long poll and deliver its response or failure through recv

**Parameters:**

- **payload** (<code>bytes</code>) – An encrypted envelope containing the sender's http_wait query.
