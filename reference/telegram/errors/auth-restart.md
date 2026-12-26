# AUTH_RESTART

Source: https://edm115.github.io/miniproto/reference/telegram/errors/auth-restart/

Restart the authorization process.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`auth.exportLoginToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/export-login-token.md), [`auth.finishPasskeyLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-passkey-login.md), [`auth.initPasskeyLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/init-passkey-login.md), [`auth.sendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/send-code.md), [`auth.signIn()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-in.md)

## Python error class

```python
from miniproto.errors import AuthRestart
```

Public access: `miniproto.errors.AuthRestart`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
