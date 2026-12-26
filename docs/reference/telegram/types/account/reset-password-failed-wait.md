---
title: "account.resetPasswordFailedWait"
description: "Telegram type account.resetPasswordFailedWait returning account.ResetPasswordResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.resetPasswordFailedWait"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe3779861"
---

## Signature

```tl
account.resetPasswordFailedWait#e3779861 retry_date:int = account.ResetPasswordResult;
```

## Result type

`account.ResetPasswordResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| retry_date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountResetPasswordFailedWait
```

Public access: `miniproto.raw.types.AccountResetPasswordFailedWait`.

## Result family

[`account.ResetPasswordResult`](/reference/telegram/types/results/account-reset-password-result/)

## Relationships

- Result family: [`account.ResetPasswordResult`](/reference/telegram/types/results/account-reset-password-result/)
- Related constructors: [`account.resetPasswordOk`](/reference/telegram/types/account/reset-password-ok/), [`account.resetPasswordRequestedWait`](/reference/telegram/types/account/reset-password-requested-wait/)
- Returned by: [`account.resetPassword()`](/reference/telegram/functions/account/reset-password/)

[Schema sources](/reference/telegram/#provenance)
