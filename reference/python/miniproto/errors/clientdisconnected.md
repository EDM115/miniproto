# miniproto.errors.ClientDisconnected

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/clientdisconnected/

## `miniproto.errors.ClientDisconnected`

```python
ClientDisconnected(message: str = 'client disconnected', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[InvokeError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invokeerror.md)</code>

Raised when invocation cannot continue because the client disconnected.

Create a disconnect failure with optional request diagnostics.

**Parameters:**

- **message** (<code>str</code>) – Disconnect explanation, redacted by the base exception.
- **request** (<code>object | None</code>) – Optional request interrupted by the client lifecycle change.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
