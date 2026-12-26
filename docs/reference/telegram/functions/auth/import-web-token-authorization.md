---
title: "auth.importWebTokenAuthorization"
description: "Telegram function auth.importWebTokenAuthorization() returning auth.Authorization."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "auth.importWebTokenAuthorization"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2db873a9"
---

## Signature

```tl
auth.importWebTokenAuthorization#2db873a9 api_id:int api_hash:string web_auth_token:string = auth.Authorization;
```

## Result type

`auth.Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| api_id | int | — | — |  |
| api_hash | string | — | — |  |
| web_auth_token | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthImportWebTokenAuthorization
```

Public access: `miniproto.raw.functions.AuthImportWebTokenAuthorization`.

## Result family

[`auth.Authorization`](/reference/telegram/types/results/auth-authorization/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`API_ID_INVALID`](/reference/telegram/errors/api-id-invalid/) | API ID invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`WEBAUTH_TOKEN_EXPIRED`](/reference/telegram/errors/webauth-token-expired/) | The specified auth token has expired. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.Authorization`](/reference/telegram/types/results/auth-authorization/)
Known selected constructors: [`auth.authorization`](/reference/telegram/types/auth/authorization/), [`auth.authorizationSignUpRequired`](/reference/telegram/types/auth/authorization-sign-up-required/)

## Related methods

[`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), [`auth.finishFirebasePnvLogin()`](/reference/telegram/functions/auth/finish-firebase-pnv-login/), [`auth.finishPasskeyLogin()`](/reference/telegram/functions/auth/finish-passkey-login/), [`auth.firebasePnvSignUp()`](/reference/telegram/functions/auth/firebase-pnv-sign-up/), [`auth.importAuthorization()`](/reference/telegram/functions/auth/import-authorization/), [`auth.importBotAuthorization()`](/reference/telegram/functions/auth/import-bot-authorization/), [`auth.recoverPassword()`](/reference/telegram/functions/auth/recover-password/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)
