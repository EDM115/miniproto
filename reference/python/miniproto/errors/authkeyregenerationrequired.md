# miniproto.errors.AuthKeyRegenerationRequired

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/authkeyregenerationrequired/

## `miniproto.errors.AuthKeyRegenerationRequired`

```python
AuthKeyRegenerationRequired(message: str = 'auth key must be regenerated', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[AuthError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/autherror.md)</code>

Authentication key is duplicated or unsynchronized and must be replaced.

Create an auth-key-regeneration failure with status code 406.

**Parameters:**

- **message** (<code>str</code>) – Telegram key-regeneration requirement text.
- **request** (<code>object | None</code>) – Optional request attempted with the unsynchronized key.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
