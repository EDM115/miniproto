---
title: "auth.authorization"
description: "Telegram type auth.authorization returning auth.Authorization."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.authorization"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2ea2c0d4"
---

## Signature

```tl
auth.authorization#2ea2c0d4 flags:# setup_password_required:flags.1?true otherwise_relogin_days:flags.1?int tmp_sessions:flags.0?int future_auth_token:flags.2?bytes user:User = auth.Authorization;
```

## Result type

`auth.Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| setup_password_required | flags.1?true | flags.1 | — |  |
| otherwise_relogin_days | flags.1?int | flags.1 | — |  |
| tmp_sessions | flags.0?int | flags.0 | — |  |
| future_auth_token | flags.2?bytes | flags.2 | — |  |
| user | User | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| setup_password_required | 1 | Controlled by `flags`; present when this bit is set. |
| otherwise_relogin_days | 1 | Controlled by `flags`; present when this bit is set. |
| tmp_sessions | 0 | Controlled by `flags`; present when this bit is set. |
| future_auth_token | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AuthAuthorization
```

Public access: `miniproto.raw.types.AuthAuthorization`.

## Result family

[`auth.Authorization`](/reference/telegram/types/results/auth-authorization/)

## Relationships

- Result family: [`auth.Authorization`](/reference/telegram/types/results/auth-authorization/)
- Related constructors: [`auth.authorizationSignUpRequired`](/reference/telegram/types/auth/authorization-sign-up-required/)
- Accepted by: [`auth.loginTokenSuccess`](/reference/telegram/types/auth/login-token-success/), [`auth.sentCodeSuccess`](/reference/telegram/types/auth/sent-code-success/)
- Returned by: [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/), [`auth.finishFirebasePnvLogin()`](/reference/telegram/functions/auth/finish-firebase-pnv-login/), [`auth.finishPasskeyLogin()`](/reference/telegram/functions/auth/finish-passkey-login/), [`auth.firebasePnvSignUp()`](/reference/telegram/functions/auth/firebase-pnv-sign-up/), [`auth.importAuthorization()`](/reference/telegram/functions/auth/import-authorization/), [`auth.importBotAuthorization()`](/reference/telegram/functions/auth/import-bot-authorization/), [`auth.importWebTokenAuthorization()`](/reference/telegram/functions/auth/import-web-token-authorization/), [`auth.recoverPassword()`](/reference/telegram/functions/auth/recover-password/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

[Schema sources](/reference/telegram/#provenance)
