# PASSWORD_REQUIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/password-required/

A [2FA password](https://core.telegram.org/api/srp) must be configured to use Telegram Passport.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.saveSecureValue()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-secure-value.md)

## Python error class

```python
from miniproto.errors import PassportPasswordRequired
```

Public access: `miniproto.errors.PassportPasswordRequired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
