# SRP_PASSWORD_CHANGED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/srp-password-changed/

Password has changed.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updatePasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-password-settings.md), [`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md)

## Python error class

```python
from miniproto.errors import SrpPasswordChanged
```

Public access: `miniproto.errors.SrpPasswordChanged`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
