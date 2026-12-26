# miniproto.errors.InvalidDatacenter

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/invaliddatacenter/

## `miniproto.errors.InvalidDatacenter`

```python
InvalidDatacenter(message: str = 'invalid datacenter', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[AuthError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/autherror.md)</code>

The requested datacenter is unavailable or Telegram rejects it.

Create an invalid-datacenter failure with status code 303.

**Parameters:**

- **message** (<code>str</code>) – Telegram data-center failure text.
- **request** (<code>object | None</code>) – Optional request associated with the data-center failure.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
