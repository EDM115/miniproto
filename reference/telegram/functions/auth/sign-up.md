# auth.signUp()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-up/

## Signature

```tl
auth.signUp#aac7b717 flags:# no_joined_notifications:flags.0?true phone_number:string phone_code_hash:string first_name:string last_name:string = auth.Authorization;
```

## Result type

`auth.Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| no_joined_notifications | flags.0?true | flags.0 | — |  |
| phone_number | string | — | — |  |
| phone_code_hash | string | — | — |  |
| first_name | string | — | — |  |
| last_name | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| no_joined_notifications | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AuthSignUp
```

Public access: `miniproto.raw.functions.AuthSignUp`.

## Result family

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FIRSTNAME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/firstname-invalid.md) | The first name is invalid. |
| 400 | [`LASTNAME_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/lastname-invalid.md) | The last name is invalid. |
| 400 | [`PHONE_CODE_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-empty.md) | phone_code is missing. |
| 400 | [`PHONE_CODE_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-expired.md) | The phone code you provided has expired. |
| 400 | [`PHONE_CODE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-code-invalid.md) | The provided phone code is invalid. |
| 400 | [`PHONE_NUMBER_FLOOD`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-flood.md) | You asked for the code too many times. |
| 400 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid.md) | The phone number is invalid. |
| 400 | [`PHONE_NUMBER_OCCUPIED`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-occupied.md) | The phone number is already in use. |
| 406 | [`PHONE_NUMBER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/phone-number-invalid-406.md) | The phone number is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)
Known selected constructors: [`auth.authorization`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization.md), [`auth.authorizationSignUpRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization-sign-up-required.md)

## Related methods

[`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), [`auth.finishFirebasePnvLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-firebase-pnv-login.md), [`auth.finishPasskeyLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-passkey-login.md), [`auth.firebasePnvSignUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/firebase-pnv-sign-up.md), [`auth.importAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-authorization.md), [`auth.importBotAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-bot-authorization.md), [`auth.importWebTokenAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-web-token-authorization.md), [`auth.recoverPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/recover-password.md), [`auth.signIn()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-in.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
