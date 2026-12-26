# miniproto.errors.Forbidden

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/forbidden/

## `miniproto.errors.Forbidden`

```python
Forbidden(message: str = 'forbidden', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code>

Classified Telegram permission failure with status code 403.

Create a forbidden error with optional request context.

**Parameters:**

- **message** (<code>str</code>) – Telegram permission-failure text.
- **request** (<code>object | None</code>) – Optional request associated with the failure.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
