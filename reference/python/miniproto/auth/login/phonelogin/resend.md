# miniproto.auth.login.PhoneLogin.resend()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/login/phonelogin/resend/

## `miniproto.auth.login.PhoneLogin.resend()`

```python
resend(*, reason: str | None = None) -> types.AuthAuthorization | None
```

Request the next delivery method once Telegram's resend timeout has elapsed.

**Parameters:**

- **reason** (<code>str | None</code>) – Optional reason the previous delivery method could not be used.
