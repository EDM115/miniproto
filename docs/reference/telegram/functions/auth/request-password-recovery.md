---
title: "auth.requestPasswordRecovery"
description: "Telegram function auth.requestPasswordRecovery() returning auth.PasswordRecovery."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "auth.requestPasswordRecovery"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd897bc66"
---

## Signature

```tl
auth.requestPasswordRecovery#d897bc66 = auth.PasswordRecovery;
```

## Result type

`auth.PasswordRecovery`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import AuthRequestPasswordRecovery
```

Public access: `miniproto.raw.functions.AuthRequestPasswordRecovery`.

## Result family

[`auth.PasswordRecovery`](/reference/telegram/types/results/auth-password-recovery/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PASSWORD_EMPTY`](/reference/telegram/errors/password-empty/) | The provided password is empty. |
| 400 | [`PASSWORD_RECOVERY_NA`](/reference/telegram/errors/password-recovery-na/) | No email was set, can't recover password via email. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.PasswordRecovery`](/reference/telegram/types/results/auth-password-recovery/)
Known selected constructors: [`auth.passwordRecovery`](/reference/telegram/types/auth/password-recovery/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
