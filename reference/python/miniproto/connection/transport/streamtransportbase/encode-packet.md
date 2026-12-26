# miniproto.connection.transport.StreamTransportBase.encode_packet()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/streamtransportbase/encode-packet/

## `miniproto.connection.transport.StreamTransportBase.encode_packet()`

```python
encode_packet(payload: bytes, *, quick_ack: bool = False) -> bytes
```

Encode one payload through the current codec without performing I/O.

**Parameters:**

- **payload** (<code>bytes</code>) – Unframed MTProto packet bytes to encode.
- **quick_ack** (<code>bool</code>) – Whether to request a mode-supported quick ACK.
