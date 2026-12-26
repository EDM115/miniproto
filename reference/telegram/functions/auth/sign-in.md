# auth.signIn()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-in/

## Signature

```tl
auth.signIn#8d52a951 flags:# phone_number:string phone_code_hash:string phone_code:flags.0?string email_verification:flags.1?EmailVerification = auth.Authorization;
```

## Result type

`auth.Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| phone_number | string | — | — |  |
| phone_code_hash | string | — | — |  |
| phone_code | flags.0?string | flags.0 | — |  |
| email_verification | flags.1?EmailVerification | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| phone_code | 0 | Controlled by `flags`; present when this bit is set. |
| email_verification | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AuthSignIn
```

Public access: `miniproto.raw.functions.AuthSignIn`.

## Result family

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PHONE_CODE_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-empty.md) | phone_code is missing. |
| 400 | [`PHONE_CODE_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-expired.md) | The phone code you provided has expired. |
| 400 | [`PHONE_CODE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-invalid.md) | The provided phone code is invalid. |
| 400 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid.md) | The phone number is invalid. |
| 400 | [`PHONE_NUMBER_UNOCCUPIED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-unoccupied.md) | The phone number is not yet being used. |
| 406 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid-406.md) | The phone number is invalid. |
| 406 | [`UPDATE_APP_TO_LOGIN`](https://edm115.github.io/miniproto/reference/telegram/errors/update-app-to-login.md) | Please update your client to login. |
| 500 | [`AUTH_RESTART`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-restart.md) | Restart the authorization process. |
| 500 | [`SIGN_IN_FAILED`](https://edm115.github.io/miniproto/reference/telegram/errors/sign-in-failed.md) | Failure while signing in. |

## Accepted types

[`EmailVerification`](https://edm115.github.io/miniproto/reference/telegram/types/results/email-verification.md)
Known selected constructors: [`emailVerificationApple`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verification-apple.md), [`emailVerificationCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verification-code.md), [`emailVerificationGoogle`](https://edm115.github.io/miniproto/reference/telegram/types/base/email-verification-google.md)

## Returned types

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)
Known selected constructors: [`auth.authorization`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization.md), [`auth.authorizationSignUpRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization-sign-up-required.md)

## Related methods

[`account.verifyEmail()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/verify-email.md), [`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), [`auth.finishFirebasePnvLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-firebase-pnv-login.md), [`auth.finishPasskeyLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-passkey-login.md), [`auth.firebasePnvSignUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/firebase-pnv-sign-up.md), [`auth.importAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-authorization.md), [`auth.importBotAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-bot-authorization.md), [`auth.importWebTokenAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-web-token-authorization.md), [`auth.recoverPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/recover-password.md), [`auth.signUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-up.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
