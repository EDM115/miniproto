# miniproto.errors.FloodWait

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/floodwait/

## `miniproto.errors.FloodWait`

```python
FloodWait(seconds: int, message: str | None = None, *, code: int = 420, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code>

Telegram pacing failure that exposes the required wait duration in seconds.

Create a flood wait with its server-provided delay and optional diagnostics.

**Parameters:**

- **seconds** (<code>int</code>) – Server-required wait duration in seconds.
- **message** (<code>str | None</code>) – Optional Telegram error text; a descriptive default is generated when absent.
- **code** (<code>int</code>) – RPC code, defaulting to Telegram's flood-wait code 420.
- **request** (<code>object | None</code>) – Optional request that triggered pacing.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
