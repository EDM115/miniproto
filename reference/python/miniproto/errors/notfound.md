# miniproto.errors.NotFound

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/notfound/

## `miniproto.errors.NotFound`

```python
NotFound(message: str = 'not found', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code>

Classified Telegram missing-resource failure with status code 404.

Create a not-found error with optional request context.

**Parameters:**

- **message** (<code>str</code>) – Telegram missing-resource text.
- **request** (<code>object | None</code>) – Optional request associated with the failure.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
