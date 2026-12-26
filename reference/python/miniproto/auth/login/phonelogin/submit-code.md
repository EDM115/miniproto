# miniproto.auth.login.PhoneLogin.submit_code()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/login/phonelogin/submit-code/

## `miniproto.auth.login.PhoneLogin.submit_code()`

```python
submit_code(code: str) -> types.AuthAuthorization | None
```

Submit a login code and return the authorization or None if another stage is required.

**Parameters:**

- **code** (<code>str</code>) – Code from Telegram, the login email, SMS or call, including any leading zeroes.
