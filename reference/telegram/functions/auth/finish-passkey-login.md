# auth.finishPasskeyLogin()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-passkey-login/

## Signature

```tl
auth.finishPasskeyLogin#9857ad07 flags:# credential:InputPasskeyCredential from_dc_id:flags.0?int from_auth_key_id:flags.0?long = auth.Authorization;
```

## Result type

`auth.Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| credential | InputPasskeyCredential | — | — |  |
| from_dc_id | flags.0?int | flags.0 | — |  |
| from_auth_key_id | flags.0?long | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| from_dc_id | 0 | Controlled by `flags`; present when this bit is set. |
| from_auth_key_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AuthFinishPasskeyLogin
```

Public access: `miniproto.raw.functions.AuthFinishPasskeyLogin`.

## Result family

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CREDENTIAL_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/credential-invalid.md) | The specified credential is invalid. |
| 400 | [`PASSKEY_ORIGIN_MISMATCH`](https://edm115.github.io/miniproto/reference/telegram/errors/passkey-origin-mismatch.md) | Third-party clients currently don't support passkeys even when changing the origin. |
| 500 | [`AUTH_RESTART`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-restart.md) | Restart the authorization process. |

## Accepted types

[`InputPasskeyCredential`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-passkey-credential.md)
Known selected constructors: [`inputPasskeyCredentialPublicKey`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-passkey-credential-public-key.md)

## Returned types

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)
Known selected constructors: [`auth.authorization`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization.md), [`auth.authorizationSignUpRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization-sign-up-required.md)

## Related methods

[`account.registerPasskey()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/register-passkey.md), [`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), [`auth.finishFirebasePnvLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-firebase-pnv-login.md), [`auth.firebasePnvSignUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/firebase-pnv-sign-up.md), [`auth.importAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-authorization.md), [`auth.importBotAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-bot-authorization.md), [`auth.importWebTokenAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-web-token-authorization.md), [`auth.recoverPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/recover-password.md), [`auth.signIn()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-in.md), [`auth.signUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-up.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
