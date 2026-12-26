# PHONE_CODE_EXPIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-expired/

The phone code you provided has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.changePhone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/change-phone.md), [`account.verifyEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/verify-email.md), [`account.verifyPhone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/verify-phone.md), [`auth.cancelCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/cancel-code.md), [`auth.resendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/resend-code.md), [`auth.signIn()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-in.md), [`auth.signUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-up.md)

## Python error class

```python
from miniproto.errors import PhoneCodeExpired
```

Public access: `miniproto.errors.PhoneCodeExpired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
