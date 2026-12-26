---
title: "auth.importAuthorization"
description: "Telegram function auth.importAuthorization() returning auth.Authorization."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "auth.importAuthorization"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa57a7dad"
---

## Signature

```tl
auth.importAuthorization#a57a7dad id:long bytes:bytes = auth.Authorization;
```

## Result type

`auth.Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| bytes | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthImportAuthorization
```

Public access: `miniproto.raw.functions.AuthImportAuthorization`.

## Result family

[`auth.Authorization`](/reference/telegram/types/results/auth-authorization/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`AUTH_BYTES_INVALID`](/reference/telegram/errors/auth-bytes-invalid/) | The provided authorization is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`USER_ID_INVALID`](/reference/telegram/errors/user-id-invalid/) | The provided user ID is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.Authorization`](/reference/telegram/types/results/auth-authorization/)
Known selected constructors: [`auth.authorization`](/reference/telegram/types/auth/authorization/), [`auth.authorizationSignUpRequired`](/reference/telegram/types/auth/authorization-sign-up-required/)

## Related methods

[`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), [`auth.finishFirebasePnvLogin()`](/reference/telegram/functions/auth/finish-firebase-pnv-login/), [`auth.finishPasskeyLogin()`](/reference/telegram/functions/auth/finish-passkey-login/), [`auth.firebasePnvSignUp()`](/reference/telegram/functions/auth/firebase-pnv-sign-up/), [`auth.importBotAuthorization()`](/reference/telegram/functions/auth/import-bot-authorization/), [`auth.importWebTokenAuthorization()`](/reference/telegram/functions/auth/import-web-token-authorization/), [`auth.recoverPassword()`](/reference/telegram/functions/auth/recover-password/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

## Availability evidence

- unauthenticated allowed

[Schema sources](/reference/telegram/#provenance)
