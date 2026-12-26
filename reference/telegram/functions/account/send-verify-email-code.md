# account.sendVerifyEmailCode()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/send-verify-email-code/

## Signature

```tl
account.sendVerifyEmailCode#98e037bb purpose:EmailVerifyPurpose email:string = account.SentEmailCode;
```

## Result type

`account.SentEmailCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| purpose | EmailVerifyPurpose | — | — |  |
| email | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountSendVerifyEmailCode
```

Public access: `miniproto.raw.functions.AccountSendVerifyEmailCode`.

## Result family

[`account.SentEmailCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-sent-email-code.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`EMAIL_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/email-invalid.md) | The specified email is invalid. |
| 400 | [`EMAIL_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/email-not-allowed.md) | The specified email cannot be used to complete the operation. |
| 400 | [`EMAIL_NOT_SETUP`](https://edm115.github.io/miniproto/reference/telegram/errors/email-not-setup.md) | In order to change the login email with emailVerifyPurposeLoginChange, an existing login email must already be set using emailVerifyPurposeLoginSetup. |
| 400 | [`PHONE_CODE_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-empty.md) | phone_code is missing. |
| 400 | [`PHONE_HASH_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-hash-expired.md) | An invalid or expired `phone_code_hash` was provided. |
| 400 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid.md) | The phone number is invalid. |

## Accepted types

[`EmailVerifyPurpose`](https://edm115.github.io/miniproto/reference/telegram/types/results/email-verify-purpose.md)
Known selected constructors: [`emailVerifyPurposeLoginChange`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verify-purpose-login-change.md), [`emailVerifyPurposeLoginSetup`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verify-purpose-login-setup.md), [`emailVerifyPurposePassport`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verify-purpose-passport.md)

## Returned types

[`account.SentEmailCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-sent-email-code.md)
Known selected constructors: [`account.sentEmailCode`](https://edm115.github.io/miniproto/reference/telegram/types/account/sent-email-code.md)

## Related methods

[`account.verifyEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/verify-email.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
