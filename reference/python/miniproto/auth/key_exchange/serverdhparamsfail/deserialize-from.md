# miniproto.auth.key_exchange.ServerDHParamsFail.deserialize_from()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/serverdhparamsfail/deserialize-from/

## `miniproto.auth.key_exchange.ServerDHParamsFail.deserialize_from()`

```python
deserialize_from(data: bytes | memoryview, offset: int) -> Self
```

Decode fields following an already-consumed failure constructor ID.

**Parameters:**

- **data** (<code>bytes | memoryview</code>) – Complete TL payload containing the response.
- **offset** (<code>int</code>) – Byte offset immediately following the failure constructor ID.
