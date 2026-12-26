# miniproto.mtproto.codec.encode_ping_delay_disconnect()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/encode-ping-delay-disconnect/

## `miniproto.mtproto.codec.encode_ping_delay_disconnect()`

```python
encode_ping_delay_disconnect(ping_id: int, disconnect_delay: int) -> bytes
```

Encode an MTProto `ping_delay_disconnect` service body.

**Parameters:**

- **ping_id** (<code>int</code>) – Caller-chosen 64-bit ping correlation ID.
- **disconnect_delay** (<code>int</code>) – Requested disconnect-delay seconds.

**Returns:**

- <code>bytes</code> – Constructor-prefixed service-body bytes.
