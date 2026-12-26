# auth.resendCode()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/resend-code/

## Signature

```tl
auth.resendCode#cae47523 flags:# phone_number:string phone_code_hash:string reason:flags.0?string = auth.SentCode;
```

## Result type

`auth.SentCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| phone_number | string | — | — |  |
| phone_code_hash | string | — | — |  |
| reason | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| reason | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AuthResendCode
```

Public access: `miniproto.raw.functions.AuthResendCode`.

## Result family

[`auth.SentCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`EMAIL_INSTALL_MISSING`](https://edm115.github.io/miniproto/reference/telegram/errors/email-install-missing.md) | Attempting to send a code to the recovery email, but no email is configured. |
| 400 | [`PHONE_CODE_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-empty.md) | phone_code is missing. |
| 400 | [`PHONE_CODE_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-expired.md) | The phone code you provided has expired. |
| 400 | [`PHONE_CODE_HASH_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-hash-empty.md) | phone_code_hash is missing. |
| 400 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid.md) | The phone number is invalid. |
| 406 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid-406.md) | The phone number is invalid. |
| 406 | [`SEND_CODE_UNAVAILABLE`](https://edm115.github.io/miniproto/reference/telegram/errors/send-code-unavailable.md) | Returned when all available options for this type of number were already used (e.g. flash-call, then SMS, then this error might be returned to trigger a second resend). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.SentCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code.md)
Known selected constructors: [`auth.sentCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code.md), [`auth.sentCodePaymentRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-payment-required.md), [`auth.sentCodeSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-success.md)

## Related methods

[`account.sendChangePhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-change-phone-code.md), [`account.sendConfirmPhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-confirm-phone-code.md), [`account.sendVerifyPhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-verify-phone-code.md), [`auth.checkPaidAuth()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-paid-auth.md), [`auth.resetLoginEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/reset-login-email.md), [`auth.sendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/send-code.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
