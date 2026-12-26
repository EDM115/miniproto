# miniproto.auth.key_exchange.ServerDHParamsOk.deserialize_from()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhparamsok/deserialize-from/

## `miniproto.auth.key_exchange.ServerDHParamsOk.deserialize_from()`

```python
deserialize_from(data: bytes | memoryview, offset: int) -> Self
```

Decode fields following an already-consumed success constructor ID.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – Complete TL payload containing the response.
- **offset** (<code>int</code>) – Byte offset immediately following the success constructor ID.
