# miniproto.connection.http.HttpTransport.send()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/http/httptransport/send/

## `miniproto.connection.http.HttpTransport.send()`

```python
send(payload: bytes, *, quick_ack: bool = False) -> None
```

Write a POST and leave its response to the session receiver

**Parameters:**

- **payload** (<code>bytes</code>) – One bounded unframed MTProto packet.
- **quick_ack** (<code>bool</code>) – Must be false because HTTP has no MTProto quick-ACK framing.
