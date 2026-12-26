# auth.sentCodePaymentRequired

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-payment-required/

## Signature

```tl
auth.sentCodePaymentRequired#f8827ebf store_product:string phone_code_hash:string support_email_address:string support_email_subject:string premium_days:int currency:string amount:long = auth.SentCode;
```

## Result type

`auth.SentCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| store_product | string | — | — |  |
| phone_code_hash | string | — | — |  |
| support_email_address | string | — | — |  |
| support_email_subject | string | — | — |  |
| premium_days | int | — | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthSentCodePaymentRequired
```

Public access: `miniproto.raw.types.AuthSentCodePaymentRequired`.

## Result family

[`auth.SentCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code.md)

## Relationships

- Result family: [`auth.SentCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code.md)
- Related constructors: [`auth.sentCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code.md), [`auth.sentCodeSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-success.md)
- Accepted by: [`account.emailVerifiedLogin`](https://edm115.github.io/miniproto/reference/telegram/types/account/email-verified-login.md), [`updateSentPhoneCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-sent-phone-code.md)
- Returned by: [`account.sendChangePhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-change-phone-code.md), [`account.sendConfirmPhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-confirm-phone-code.md), [`account.sendVerifyPhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-verify-phone-code.md), [`auth.checkPaidAuth()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-paid-auth.md), [`auth.resendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/resend-code.md), [`auth.resetLoginEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/reset-login-email.md), [`auth.sendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/send-code.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
