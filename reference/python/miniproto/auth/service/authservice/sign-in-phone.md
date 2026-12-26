# miniproto.auth.service.AuthService.sign_in_phone()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/sign-in-phone/

## `miniproto.auth.service.AuthService.sign_in_phone()`

```python
sign_in_phone(phone: str, code_callback: Callback0, password_callback: Callback0 | None = None) -> object
```

Sign in a phone-number account, requesting a code and optional 2FA password.

**Parameters:**

- **phone** (<code>str</code>) – Account phone number sent to `auth.sendCode`.
- **code_callback** (<code>[Callback0](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/callback0.md)</code>) – Callable that returns or awaits the verification code.
- **password_callback** (<code>[Callback0](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/callback0.md) | None</code>) – Callable used only when Telegram requires two-factor authentication.

**Returns:**

- <code>object</code> – The successful Telegram authorization object.

**Raises:**

- <code>[PasswordRequired](https://edm115.github.io/miniproto/reference/python/miniproto/errors/passwordrequired.md)</code> – If the account needs 2FA and no password callback was provided.
- <code>[SignUpRequired](https://edm115.github.io/miniproto/reference/python/miniproto/errors/signuprequired.md)</code> – If the number has no Telegram account.
- <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code> – If Telegram returns an unexpected result for an authorization request.
