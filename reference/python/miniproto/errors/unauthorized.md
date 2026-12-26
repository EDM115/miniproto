# miniproto.errors.Unauthorized

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/unauthorized/

## `miniproto.errors.Unauthorized`

```python
Unauthorized(message: str = 'unauthorized', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code>

Classified Telegram authorization failure with status code 401.

Create an unauthorized error with optional request context.

**Parameters:**

- **message** (<code>str</code>) – Telegram authorization-failure text.
- **request** (<code>object | None</code>) – Optional request associated with the failure.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
