# miniproto.auth.service.AuthService.sign_in_bot()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice/sign-in-bot/

## `miniproto.auth.service.AuthService.sign_in_bot()`

```python
sign_in_bot(token: str) -> object
```

Authorize a bot token and persist the authenticated bot identity.

**Parameters:**

- **token** (<code>str</code>) – Bot authorization token supplied by BotFather.

**Returns:**

- <code>object</code> – The successful Telegram authorization object.

**Raises:**

- <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code> – If Telegram does not return an authorization object.
