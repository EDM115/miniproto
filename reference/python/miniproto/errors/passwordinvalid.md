# miniproto.errors.PasswordInvalid

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/passwordinvalid/

## `miniproto.errors.PasswordInvalid`

```python
PasswordInvalid(message: str = 'invalid 2FA password', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[AuthError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/autherror.md)</code>

Authentication flow received an invalid two-factor password.

Create a password-invalid failure with status code 400.

**Parameters:**

- **message** (<code>str</code>) – Two-factor-password failure text.
- **request** (<code>object | None</code>) – Optional password-check request associated with the failure.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
