# auth.recoverPassword()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/recover-password/

## Signature

```tl
auth.recoverPassword#37096c70 flags:# code:string new_settings:flags.0?account.PasswordInputSettings = auth.Authorization;
```

## Result type

`auth.Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| code | string | — | — |  |
| new_settings | flags.0?account.PasswordInputSettings | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| new_settings | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AuthRecoverPassword
```

Public access: `miniproto.raw.functions.AuthRecoverPassword`.

## Result family

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CODE_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/code-empty.md) | The provided code is empty. |
| 400 | [`NEW_SETTINGS_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/new-settings-invalid.md) | The new password settings are invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`account.PasswordInputSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-password-input-settings.md)
Known selected constructors: [`account.passwordInputSettings`](https://edm115.github.io/miniproto/reference/telegram/types/account/password-input-settings.md)

## Returned types

[`auth.Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-authorization.md)
Known selected constructors: [`auth.authorization`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization.md), [`auth.authorizationSignUpRequired`](https://edm115.github.io/miniproto/reference/telegram/types/auth/authorization-sign-up-required.md)

## Related methods

[`account.updatePasswordSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-password-settings.md), [`auth.checkPassword()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/check-password.md), [`auth.finishFirebasePnvLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-firebase-pnv-login.md), [`auth.finishPasskeyLogin()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/finish-passkey-login.md), [`auth.firebasePnvSignUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/firebase-pnv-sign-up.md), [`auth.importAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-authorization.md), [`auth.importBotAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-bot-authorization.md), [`auth.importWebTokenAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/import-web-token-authorization.md), [`auth.signIn()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-in.md), [`auth.signUp()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/sign-up.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
