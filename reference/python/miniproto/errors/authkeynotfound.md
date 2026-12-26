# miniproto.errors.AuthKeyNotFound

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/authkeynotfound/

## `miniproto.errors.AuthKeyNotFound`

```python
AuthKeyNotFound(message: str = 'auth key not registered', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[AuthError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/autherror.md)</code>

Authentication key is invalid, unregistered or no longer available.

Create an auth-key-not-found failure with status code 401.

**Parameters:**

- **message** (<code>str</code>) – Telegram auth-key failure text.
- **request** (<code>object | None</code>) – Optional request attempted with the unavailable key.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
