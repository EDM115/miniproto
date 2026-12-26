# EMAIL_NOT_SETUP

Source: https://edm115.github.io/miniproto/reference/telegram/errors/email-not-setup/

In order to change the login email with emailVerifyPurposeLoginChange, an existing login email must already be set using emailVerifyPurposeLoginSetup.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.sendVerifyEmailCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-verify-email-code.md)

## Python error class

```python
from miniproto.errors import EmailNotSetup
```

Public access: `miniproto.errors.EmailNotSetup`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
