---
title: "account.resetPasswordOk"
description: "Telegram type account.resetPasswordOk returning account.ResetPasswordResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.resetPasswordOk"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe926d63e"
---

## Signature

```tl
account.resetPasswordOk#e926d63e = account.ResetPasswordResult;
```

## Result type

`account.ResetPasswordResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import AccountResetPasswordOk
```

Public access: `miniproto.raw.types.AccountResetPasswordOk`.

## Result family

[`account.ResetPasswordResult`](/reference/telegram/types/results/account-reset-password-result/)

## Relationships

- Result family: [`account.ResetPasswordResult`](/reference/telegram/types/results/account-reset-password-result/)
- Related constructors: [`account.resetPasswordFailedWait`](/reference/telegram/types/account/reset-password-failed-wait/), [`account.resetPasswordRequestedWait`](/reference/telegram/types/account/reset-password-requested-wait/)
- Returned by: [`account.resetPassword()`](/reference/telegram/functions/account/reset-password/)

[Schema sources](/reference/telegram/#provenance)
