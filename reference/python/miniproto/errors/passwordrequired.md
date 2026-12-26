# miniproto.errors.PasswordRequired

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/passwordrequired/

## `miniproto.errors.PasswordRequired`

```python
PasswordRequired(message: str = '2FA password required', *, request: object | None = None, context: Mapping[str, Any] | None = None) -> None
```

Bases: <code>[AuthError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/autherror.md)</code>

Authentication flow requires a configured two-factor password.

Create a password-required failure with status code 401.

**Parameters:**

- **message** (<code>str</code>) – Two-factor-password requirement text.
- **request** (<code>object | None</code>) – Optional authentication request associated with the failure.
- **context** (<code>Mapping[str, Any] | None</code>) – Optional secret-safe diagnostic metadata.
