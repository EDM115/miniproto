# miniproto.mtproto.codec.encode_ping()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/encode-ping/

## `miniproto.mtproto.codec.encode_ping()`

```python
encode_ping(ping_id: int) -> bytes
```

Encode an MTProto `ping` service body.

**Parameters:**

- **ping_id** (<code>int</code>) – Caller-chosen 64-bit ping correlation ID.

**Returns:**

- <code>bytes</code> – Constructor-prefixed `ping` body bytes.
