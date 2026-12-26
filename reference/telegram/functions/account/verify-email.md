# account.verifyEmail()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/verify-email/

## Signature

```tl
account.verifyEmail#032da4cf purpose:EmailVerifyPurpose verification:EmailVerification = account.EmailVerified;
```

## Result type

`account.EmailVerified`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| purpose | EmailVerifyPurpose | — | — |  |
| verification | EmailVerification | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountVerifyEmail
```

Public access: `miniproto.raw.functions.AccountVerifyEmail`.

## Result family

[`account.EmailVerified`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-email-verified.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CODE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/code-invalid.md) | Code invalid. |
| 400 | [`EMAIL_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/email-invalid.md) | The specified email is invalid. |
| 400 | [`EMAIL_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/email-not-allowed.md) | The specified email cannot be used to complete the operation. |
| 400 | [`EMAIL_VERIFY_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/email-verify-expired.md) | The verification email has expired. |
| 400 | [`PHONE_CODE_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-expired.md) | The phone code you provided has expired. |
| 400 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid.md) | The phone number is invalid. |

## Accepted types

[`EmailVerification`](https://edm115.github.io/miniproto/reference/telegram/types/results/email-verification.md), [`EmailVerifyPurpose`](https://edm115.github.io/miniproto/reference/telegram/types/results/email-verify-purpose.md)
Known selected constructors: [`emailVerificationApple`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verification-apple.md), [`emailVerificationCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verification-code.md), [`emailVerificationGoogle`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verification-google.md), [`emailVerifyPurposeLoginChange`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verify-purpose-login-change.md), [`emailVerifyPurposeLoginSetup`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verify-purpose-login-setup.md), [`emailVerifyPurposePassport`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verify-purpose-passport.md)

## Returned types

[`account.EmailVerified`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-email-verified.md)
Known selected constructors: [`account.emailVerified`](https://edm115.github.io/miniproto/reference/telegram/types/account/email-verified.md), [`account.emailVerifiedLogin`](https://edm115.github.io/miniproto/reference/telegram/types/account/email-verified-login.md)

## Related methods

[`account.sendVerifyEmailCode()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/send-verify-email-code.md), [`auth.signIn()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-in.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
