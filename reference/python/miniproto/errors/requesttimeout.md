# miniproto.errors.RequestTimeout

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/requesttimeout/

## `miniproto.errors.RequestTimeout`

```python
RequestTimeout(message: str = 'request timed out', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[InvokeError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invokeerror.md)</code>

Raised when the client-side request deadline expires.

Create a request-timeout failure with optional request diagnostics.

**Parameters:**

- **message** (<code>str</code>) – Timeout explanation, redacted by the base exception.
- **request** (<code>object | None</code>) – Optional request that exceeded its local deadline.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
