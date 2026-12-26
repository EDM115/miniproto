# miniproto.errors.BadRequest

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/badrequest/

## `miniproto.errors.BadRequest`

```python
BadRequest(message: str = 'bad request', *, code: int = 400, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code>

Classified client-side Telegram RPC error, normally status code 400.

Create a bad-request error, defaulting its code to 400.

**Parameters:**

- **message** (<code>str</code>) – Telegram error text, redacted by the base exception.
- **code** (<code>int</code>) – RPC status code, defaulting to Telegram's bad-request code.
- **request** (<code>object | None</code>) – Optional request associated with the error.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
