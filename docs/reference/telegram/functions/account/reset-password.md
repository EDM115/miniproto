---
title: "account.resetPassword"
description: "Telegram function account.resetPassword() returning account.ResetPasswordResult."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.resetPassword"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9308ce1b"
---

## Signature

```tl
account.resetPassword#9308ce1b = account.ResetPasswordResult;
```

## Result type

`account.ResetPasswordResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import AccountResetPassword
```

Public access: `miniproto.raw.functions.AccountResetPassword`.

## Result family

[`account.ResetPasswordResult`](/reference/telegram/types/results/account-reset-password-result/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`PASSWORD_EMPTY`](/reference/telegram/errors/password-empty/) | The provided password is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.ResetPasswordResult`](/reference/telegram/types/results/account-reset-password-result/)
Known selected constructors: [`account.resetPasswordFailedWait`](/reference/telegram/types/account/reset-password-failed-wait/), [`account.resetPasswordOk`](/reference/telegram/types/account/reset-password-ok/), [`account.resetPasswordRequestedWait`](/reference/telegram/types/account/reset-password-requested-wait/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
