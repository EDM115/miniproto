# miniproto.invoke.should_retry_rpc_error()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/should-retry-rpc-error/

## `miniproto.invoke.should_retry_rpc_error()`

```python
should_retry_rpc_error(error: RpcError) -> bool
```

Return whether a classified server-side RPC failure is transient enough to retry.

**Parameters:**

- **error** (<code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code>) – Classified RPC failure whose type and numeric code are inspected.
