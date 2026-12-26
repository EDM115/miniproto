# miniproto.errors.RpcTimeout

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpctimeout/

## `miniproto.errors.RpcTimeout`

```python
RpcTimeout(message: str = 'RPC timeout', *, code: int | None = -503, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code>

Classified Telegram-side or transport RPC timeout, commonly code -503.

Create an RPC timeout while preserving an explicit server code.

**Parameters:**

- **message** (<code>str</code>) – Telegram or transport timeout explanation.
- **code** (<code>int | None</code>) – Optional RPC code, defaulting to the common `-503` timeout code.
- **request** (<code>object | None</code>) – Optional request associated with the timeout.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
