# auth.sendCode()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/send-code/

## Signature

```tl
auth.sendCode#a677244f phone_number:string api_id:int api_hash:string settings:CodeSettings = auth.SentCode;
```

## Result type

`auth.SentCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone_number | string | — | — |  |
| api_id | int | — | — |  |
| api_hash | string | — | — |  |
| settings | CodeSettings | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthSendCode
```

Public access: `miniproto.raw.functions.AuthSendCode`.

## Result family

[`auth.SentCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`API_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/api-id-invalid.md) | API ID invalid. |
| 400 | [`API_ID_PUBLISHED_FLOOD`](https://edm115.github.io/miniproto/reference/telegram/errors/api-id-published-flood.md) | This API id was published somewhere, you can't use it now. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PHONE_NUMBER_APP_SIGNUP_FORBIDDEN`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-app-signup-forbidden.md) | You can't sign up using this app. |
| 400 | [`PHONE_NUMBER_BANNED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-banned.md) | The provided phone number is banned from telegram. |
| 400 | [`PHONE_NUMBER_FLOOD`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-flood.md) | You asked for the code too many times. |
| 400 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid.md) | The phone number is invalid. |
| 400 | [`PHONE_PASSWORD_PROTECTED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-password-protected.md) | This phone is password protected. |
| 400 | [`SMS_CODE_CREATE_FAILED`](https://edm115.github.io/miniproto/reference/telegram/errors/sms-code-create-failed.md) | An error occurred while creating the SMS code. |
| 406 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid-406.md) | The phone number is invalid. |
| 406 | [`PHONE_PASSWORD_FLOOD`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-password-flood.md) | You have tried logging in too many times. |
| 406 | [`UPDATE_APP_TO_LOGIN`](https://edm115.github.io/miniproto/reference/telegram/errors/update-app-to-login.md) | Please update your client to login. |
| 500 | [`AUTH_RESTART`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-restart.md) | Restart the authorization process. |
| 500 | [`AUTH_RESTART_%d`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-restart-500.md) | Internal error (debug info %d), please repeat the method call. |

## Accepted types

[`CodeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/code-settings.md)
Known selected constructors: [`codeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/code-settings.md)

## Returned types

[`auth.SentCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-sent-code.md)
Known selected constructors: [`auth.sentCode`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code.md), [`auth.sentCodePaymentRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-payment-required.md), [`auth.sentCodeSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/auth/sent-code-success.md)

## Related methods

[`account.sendChangePhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-change-phone-code.md), [`account.sendConfirmPhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-confirm-phone-code.md), [`account.sendVerifyPhoneCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-verify-phone-code.md), [`auth.checkPaidAuth()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-paid-auth.md), [`auth.resendCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/resend-code.md), [`auth.resetLoginEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/reset-login-email.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
