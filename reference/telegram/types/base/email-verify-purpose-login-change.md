# emailVerifyPurposeLoginChange

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/email-verify-purpose-login-change/

## Signature

```tl
emailVerifyPurposeLoginChange#527d22eb = EmailVerifyPurpose;
```

## Result type

`EmailVerifyPurpose`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import EmailVerifyPurposeLoginChange
```

Public access: `miniproto.raw.types.EmailVerifyPurposeLoginChange`.

## Result family

[`EmailVerifyPurpose`](https://edm115.github.io/miniproto/reference/telegram/types/results/email-verify-purpose.md)

## Relationships

- Result family: [`EmailVerifyPurpose`](https://edm115.github.io/miniproto/reference/telegram/types/results/email-verify-purpose.md)
- Related constructors: [`emailVerifyPurposeLoginSetup`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verify-purpose-login-setup.md), [`emailVerifyPurposePassport`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verify-purpose-passport.md)
- Accepted by: [`account.sendVerifyEmailCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-verify-email-code.md), [`account.verifyEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/verify-email.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
