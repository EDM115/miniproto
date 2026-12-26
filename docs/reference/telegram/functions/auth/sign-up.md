---
title: "auth.signUp"
description: "Telegram function auth.signUp() returning auth.Authorization."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "auth.signUp"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0xaac7b717"
---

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

[`auth.Authorization`](/reference/telegram/types/results/auth-authorization/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FIRSTNAME_INVALID`](/reference/telegram/errors/firstname-invalid/) | The first name is invalid. |
| 400 | [`LASTNAME_INVALID`](/reference/telegram/errors/lastname-invalid/) | The last name is invalid. |
| 400 | [`PHONE_CODE_EMPTY`](/reference/telegram/errors/phone-code-empty/) | phone_code is missing. |
| 400 | [`PHONE_CODE_EXPIRED`](/reference/telegram/errors/phone-code-expired/) | The phone code you provided has expired. |
| 400 | [`PHONE_CODE_INVALID`](/reference/telegram/errors/phone-code-invalid/) | The provided phone code is invalid. |
| 400 | [`PHONE_NUMBER_FLOOD`](/reference/telegram/errors/phone-number-flood/) | You asked for the code too many times. |
| 400 | [`PHONE_NUMBER_INVALID`](/reference/telegram/errors/phone-number-invalid/) | The phone number is invalid. |
| 400 | [`PHONE_NUMBER_OCCUPIED`](/reference/telegram/errors/phone-number-occupied/) | The phone number is already in use. |
| 406 | [`PHONE_NUMBER_INVALID`](/reference/telegram/errors/phone-number-invalid-406/) | The phone number is invalid. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.Authorization`](/reference/telegram/types/results/auth-authorization/)
Known selected constructors: [`auth.authorization`](/reference/telegram/types/auth/authorization/), [`auth.authorizationSignUpRequired`](/reference/telegram/types/auth/authorization-sign-up-required/)

## Related methods

[`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), [`auth.finishFirebasePnvLogin()`](/reference/telegram/functions/auth/finish-firebase-pnv-login/), [`auth.finishPasskeyLogin()`](/reference/telegram/functions/auth/finish-passkey-login/), [`auth.firebasePnvSignUp()`](/reference/telegram/functions/auth/firebase-pnv-sign-up/), [`auth.importAuthorization()`](/reference/telegram/functions/auth/import-authorization/), [`auth.importBotAuthorization()`](/reference/telegram/functions/auth/import-bot-authorization/), [`auth.importWebTokenAuthorization()`](/reference/telegram/functions/auth/import-web-token-authorization/), [`auth.recoverPassword()`](/reference/telegram/functions/auth/recover-password/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)
