---
title: "auth.authorizationSignUpRequired"
description: "Telegram type auth.authorizationSignUpRequired returning auth.Authorization."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.authorizationSignUpRequired"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0x44747e9a"
---

## Signature

```tl
auth.authorizationSignUpRequired#44747e9a flags:# terms_of_service:flags.0?help.TermsOfService = auth.Authorization;
```

## Result type

`auth.Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| terms_of_service | flags.0?help.TermsOfService | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| terms_of_service | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AuthAuthorizationSignUpRequired
```

Public access: `miniproto.raw.types.AuthAuthorizationSignUpRequired`.

## Result family

[`auth.Authorization`](/reference/telegram/types/results/auth-authorization/)

## Relationships

- Result family: [`auth.Authorization`](/reference/telegram/types/results/auth-authorization/)
- Related constructors: [`auth.authorization`](/reference/telegram/types/auth/authorization/)
- Accepted by: [`auth.loginTokenSuccess`](/reference/telegram/types/auth/login-token-success/), [`auth.sentCodeSuccess`](/reference/telegram/types/auth/sent-code-success/)
- Returned by: [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), [`auth.finishFirebasePnvLogin()`](/reference/telegram/functions/auth/finish-firebase-pnv-login/), [`auth.finishPasskeyLogin()`](/reference/telegram/functions/auth/finish-passkey-login/), [`auth.firebasePnvSignUp()`](/reference/telegram/functions/auth/firebase-pnv-sign-up/), [`auth.importAuthorization()`](/reference/telegram/functions/auth/import-authorization/), [`auth.importBotAuthorization()`](/reference/telegram/functions/auth/import-bot-authorization/), [`auth.importWebTokenAuthorization()`](/reference/telegram/functions/auth/import-web-token-authorization/), [`auth.recoverPassword()`](/reference/telegram/functions/auth/recover-password/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

[Schema sources](/reference/telegram/#provenance)
