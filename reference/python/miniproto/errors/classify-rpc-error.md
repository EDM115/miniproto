# miniproto.errors.classify_rpc_error()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/classify-rpc-error/

## `miniproto.errors.classify_rpc_error()`

```python
classify_rpc_error(error: RpcError) -> RpcError
```

Return the specific Telegram error while retaining its wire code, request and context.

**Parameters:**

- **error** (<code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code>) – Raw or already classified RPC failure.
