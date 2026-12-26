# emailVerifyPurposeLoginSetup

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/email-verify-purpose-login-setup/

## Signature

```tl
emailVerifyPurposeLoginSetup#4345be73 phone_number:string phone_code_hash:string = EmailVerifyPurpose;
```

## Result type

`EmailVerifyPurpose`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone_number | string | — | — |  |
| phone_code_hash | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmailVerifyPurposeLoginSetup
```

Public access: `miniproto.raw.types.EmailVerifyPurposeLoginSetup`.

## Result family

[`EmailVerifyPurpose`](https://edm115.github.io/miniproto/reference/telegram/types/results/email-verify-purpose.md)

## Relationships

- Result family: [`EmailVerifyPurpose`](https://edm115.github.io/miniproto/reference/telegram/types/results/email-verify-purpose.md)
- Related constructors: [`emailVerifyPurposeLoginChange`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verify-purpose-login-change.md), [`emailVerifyPurposePassport`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verify-purpose-passport.md)
- Accepted by: [`account.sendVerifyEmailCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-verify-email-code.md), [`account.verifyEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/verify-email.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
