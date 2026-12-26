# auth.sentCode

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code/

## Signature

```tl
auth.sentCode#5e002502 flags:# type:auth.SentCodeType phone_code_hash:string next_type:flags.1?auth.CodeType timeout:flags.2?int = auth.SentCode;
```

## Result type

`auth.SentCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| type | auth.SentCodeType | — | — |  |
| phone_code_hash | string | — | — |  |
| next_type | flags.1?auth.CodeType | flags.1 | — |  |
| timeout | flags.2?int | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_type | 1 | Controlled by `flags`; present when this bit is set. |
| timeout | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AuthSentCode
```

Public access: `miniproto.raw.types.AuthSentCode`.

## Result family

[`auth.SentCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code.md)

## Relationships

- Result family: [`auth.SentCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code.md)
- Related constructors: [`auth.sentCodePaymentRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-payment-required.md), [`auth.sentCodeSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-success.md)
- Accepted by: [`account.emailVerifiedLogin`](https://edm115.github.io/miniproto/reference/telegram/types/account/email-verified-login.md), [`updateSentPhoneCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-sent-phone-code.md)
- Returned by: [`account.sendChangePhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-change-phone-code.md), [`account.sendConfirmPhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-confirm-phone-code.md), [`account.sendVerifyPhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-verify-phone-code.md), [`auth.checkPaidAuth()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-paid-auth.md), [`auth.resendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/resend-code.md), [`auth.resetLoginEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/reset-login-email.md), [`auth.sendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/send-code.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
