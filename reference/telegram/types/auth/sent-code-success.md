# auth.sentCodeSuccess

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-success/

## Signature

```tl
auth.sentCodeSuccess#2390fe44 authorization:auth.Authorization = auth.SentCode;
```

## Result type

`auth.SentCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| authorization | auth.Authorization | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthSentCodeSuccess
```

Public access: `miniproto.raw.types.AuthSentCodeSuccess`.

## Result family

[`auth.SentCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code.md)

## Relationships

- Result family: [`auth.SentCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code.md)
- Related constructors: [`auth.sentCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code.md), [`auth.sentCodePaymentRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-payment-required.md)
- Accepted by: [`account.emailVerifiedLogin`](https://edm115.github.io/miniproto/reference/telegram/types/account/email-verified-login.md), [`updateSentPhoneCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-sent-phone-code.md)
- Returned by: [`account.sendChangePhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-change-phone-code.md), [`account.sendConfirmPhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-confirm-phone-code.md), [`account.sendVerifyPhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-verify-phone-code.md), [`auth.checkPaidAuth()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-paid-auth.md), [`auth.resendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/resend-code.md), [`auth.resetLoginEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/reset-login-email.md), [`auth.sendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/send-code.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
