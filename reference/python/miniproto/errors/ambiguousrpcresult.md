# miniproto.errors.AmbiguousRpcResult

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/ambiguousrpcresult/

## `miniproto.errors.AmbiguousRpcResult`

```python
AmbiguousRpcResult(message: str = 'RPC result is ambiguous; the request may have executed', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[MiniprotoError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/miniprotoerror.md)</code>

The transport failed after an RPC may already have reached Telegram.

Capture a possibly executed request and redact supported diagnostic values.

**Parameters:**

- **message** (<code>str</code>) – Human-readable ambiguity explanation, redacted for exception output.
- **request** (<code>object | None</code>) – Optional raw request that may have reached Telegram.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional diagnostic fields rendered with secret redaction.
