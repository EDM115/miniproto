# miniproto.errors.ProtocolValidationError

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror/

## `miniproto.errors.ProtocolValidationError`

```python
ProtocolValidationError(reason: str, *, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[MiniprotoError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/miniprotoerror.md)</code>, <code>ValueError</code>

An authenticated MTProto message violated the inbound protocol contract.

Capture a validation reason and optional diagnostic context safely.

**Parameters:**

- **reason** (<code>str</code>) – Protocol rule that the inbound authenticated message violated.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional diagnostic fields rendered through secret-safe formatting.
