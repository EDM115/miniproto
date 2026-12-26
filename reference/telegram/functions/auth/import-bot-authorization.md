# auth.importBotAuthorization()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-bot-authorization/

## Signature

```tl
auth.importBotAuthorization#67a3ff2c flags:int api_id:int api_hash:string bot_auth_token:string = auth.Authorization;
```

## Result type

`auth.Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | int | — | — |  |
| api_id | int | — | — |  |
| api_hash | string | — | — |  |
| bot_auth_token | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthImportBotAuthorization
```

Public access: `miniproto.raw.functions.AuthImportBotAuthorization`.

## Result family

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`ACCESS_TOKEN_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/access-token-expired.md) | Access token expired. |
| 400 | [`ACCESS_TOKEN_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/access-token-invalid.md) | Access token invalid. |
| 400 | [`API_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/api-id-invalid.md) | API ID invalid. |
| 400 | [`API_ID_PUBLISHED_FLOOD`](https://edm115.github.io/miniproto/reference/telegram/errors/api-id-published-flood.md) | This API id was published somewhere, you can't use it now. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)
Known selected constructors: [`auth.authorization`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization.md), [`auth.authorizationSignUpRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization-sign-up-required.md)

## Related methods

[`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), [`auth.finishFirebasePnvLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-firebase-pnv-login.md), [`auth.finishPasskeyLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-passkey-login.md), [`auth.firebasePnvSignUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/firebase-pnv-sign-up.md), [`auth.importAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-authorization.md), [`auth.importWebTokenAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-web-token-authorization.md), [`auth.recoverPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/recover-password.md), [`auth.signIn()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-in.md), [`auth.signUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-up.md)

## Availability evidence

- unauthenticated allowed

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
