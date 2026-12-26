# EMAIL_INSTALL_MISSING

Source: https://edm115.github.io/miniproto/reference/telegram/errors/email-install-missing/

Attempting to send a code to the recovery email, but no email is configured.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.resendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/resend-code.md), [`auth.resetLoginEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/reset-login-email.md)

## Python error class

```python
from miniproto.errors import EmailInstallMissing
```

Public access: `miniproto.errors.EmailInstallMissing`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
