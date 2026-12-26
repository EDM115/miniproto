# miniproto.auth.service.AuthService.begin_phone_login()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/begin-phone-login/

## `miniproto.auth.service.AuthService.begin_phone_login()`

```python
begin_phone_login(phone: str, *, active: Callable[[], bool] | None = None, on_complete: Callable[[object], Awaitable[None]] | None = None) -> PhoneLogin
```

Begin a login with saved future tokens, letting Telegram choose the next challenge.

**Parameters:**

- **phone** (<code>str</code>) – Phone number with international country code.
- **active** (<code>Callable[[], bool] | None</code>) – Optional guard against a superseded login.
- **on_complete** (<code>Callable[[object], Awaitable[None]] | None</code>) – Optional callback receiving the stored Telegram authorization.
