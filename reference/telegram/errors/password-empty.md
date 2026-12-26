# PASSWORD_EMPTY

Source: https://edm115.github.io/miniproto/reference/telegram/errors/password-empty/

The provided password is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.resetPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/reset-password.md), [`auth.requestPasswordRecovery()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/request-password-recovery.md)

## Python error class

```python
from miniproto.errors import PasswordEmpty
```

Public access: `miniproto.errors.PasswordEmpty`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
