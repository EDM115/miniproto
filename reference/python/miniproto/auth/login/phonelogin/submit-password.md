# miniproto.auth.login.PhoneLogin.submit_password()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/login/phonelogin/submit-password/

## `miniproto.auth.login.PhoneLogin.submit_password()`

```python
submit_password(password: str) -> types.AuthAuthorization
```

Complete two-step verification with a fresh server challenge.

**Parameters:**

- **password** (<code>str</code>) – Telegram two-step verification password, never written to session storage.
