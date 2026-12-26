# miniproto.mtproto.codec.RpcErrorBody

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/rpcerrorbody/

## `miniproto.mtproto.codec.RpcErrorBody`

```python
RpcErrorBody(error_code: int, error_message: str) -> None
```

Decoded MTProto `rpc_error` result body.

**Attributes:**

- **error_code** (<code>int</code>) – Telegram RPC error code.
- **error_message** (<code>str</code>) – Telegram RPC error name or detail string.
