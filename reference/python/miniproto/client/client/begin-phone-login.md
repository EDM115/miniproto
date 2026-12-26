# miniproto.client.Client.begin_phone_login()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/begin-phone-login/

## `miniproto.client.Client.begin_phone_login()`

```python
begin_phone_login(phone: str) -> PhoneLogin
```

Start a step-by-step login for an interactive UI or a command-line prompt.

**Parameters:**

- **phone** (<code>str</code>) – International phone number including the country code.

**Returns:**

- <code>[PhoneLogin](https://edm115.github.io/miniproto/reference/python/miniproto/auth/login/phonelogin.md)</code> – The active `PhoneLogin`. Inspect its stage before asking for a code. Telegram may authorize a saved future token immediately, request two-step verification, or require email setup.
