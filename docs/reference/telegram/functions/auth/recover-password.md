---
title: "auth.recoverPassword"
description: "Telegram function auth.recoverPassword() returning auth.Authorization."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "auth.recoverPassword"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0x37096c70"
---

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

[`auth.Authorization`](/reference/telegram/types/results/auth-authorization/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CODE_EMPTY`](/reference/telegram/errors/code-empty/) | The provided code is empty. |
| 400 | [`NEW_SETTINGS_INVALID`](/reference/telegram/errors/new-settings-invalid/) | The new password settings are invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`account.PasswordInputSettings`](/reference/telegram/types/results/account-password-input-settings/)
Known selected constructors: [`account.passwordInputSettings`](/reference/telegram/types/account/password-input-settings/)

## Returned types

[`auth.Authorization`](/reference/telegram/types/results/auth-authorization/)
Known selected constructors: [`auth.authorization`](/reference/telegram/types/auth/authorization/), [`auth.authorizationSignUpRequired`](/reference/telegram/types/auth/authorization-sign-up-required/)

## Related methods

[`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/), [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), [`auth.finishFirebasePnvLogin()`](/reference/telegram/functions/auth/finish-firebase-pnv-login/), [`auth.finishPasskeyLogin()`](/reference/telegram/functions/auth/finish-passkey-login/), [`auth.firebasePnvSignUp()`](/reference/telegram/functions/auth/firebase-pnv-sign-up/), [`auth.importAuthorization()`](/reference/telegram/functions/auth/import-authorization/), [`auth.importBotAuthorization()`](/reference/telegram/functions/auth/import-bot-authorization/), [`auth.importWebTokenAuthorization()`](/reference/telegram/functions/auth/import-web-token-authorization/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
