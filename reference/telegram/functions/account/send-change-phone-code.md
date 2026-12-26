# account.sendChangePhoneCode()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/send-change-phone-code/

## Signature

```tl
account.sendChangePhoneCode#82574ae5 phone_number:string settings:CodeSettings = auth.SentCode;
```

## Result type

`auth.SentCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone_number | string | — | — |  |
| settings | CodeSettings | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountSendChangePhoneCode
```

Public access: `miniproto.raw.functions.AccountSendChangePhoneCode`.

## Result family

[`auth.SentCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PHONE_NUMBER_BANNED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-banned.md) | The provided phone number is banned from telegram. |
| 400 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid.md) | The phone number is invalid. |
| 400 | [`PHONE_NUMBER_OCCUPIED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-occupied.md) | The phone number is already in use. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 406 | [`FRESH_CHANGE_PHONE_FORBIDDEN`](https://edm115.github.io/miniproto/reference/telegram/errors/fresh-change-phone-forbidden.md) | You can't change phone number right after logging in, please wait at least 24 hours. |
| 406 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid-406.md) | The phone number is invalid. |

## Accepted types

[`CodeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/code-settings.md)
Known selected constructors: [`codeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/code-settings.md)

## Returned types

[`auth.SentCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code.md)
Known selected constructors: [`auth.sentCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code.md), [`auth.sentCodePaymentRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-payment-required.md), [`auth.sentCodeSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-success.md)

## Related methods

[`account.sendConfirmPhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-confirm-phone-code.md), [`account.sendVerifyPhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-verify-phone-code.md), [`auth.checkPaidAuth()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-paid-auth.md), [`auth.resendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/resend-code.md), [`auth.resetLoginEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/reset-login-email.md), [`auth.sendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/send-code.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
