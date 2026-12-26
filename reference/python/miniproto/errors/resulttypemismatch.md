# miniproto.errors.ResultTypeMismatch

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/resulttypemismatch/

## `miniproto.errors.ResultTypeMismatch`

```python
ResultTypeMismatch(expected: str, actual: object, *, request: object | None = None) -> None
```

Bases: <code>[InvokeError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invokeerror.md)</code>

Raised when an RPC result does not match the requested result contract.

Record expected and actual result type names for a failed invocation.

**Parameters:**

- **expected** (<code>str</code>) – Declared TL result type expected by the request.
- **actual** (<code>object</code>) – Decoded result object that failed the type contract.
- **request** (<code>object | None</code>) – Optional original request retained for diagnostics.
