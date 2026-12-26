---
title: "account.resetPasswordRequestedWait"
description: "Telegram type account.resetPasswordRequestedWait returning account.ResetPasswordResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.resetPasswordRequestedWait"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe9effc7d"
---

## Signature

```tl
account.resetPasswordRequestedWait#e9effc7d until_date:int = account.ResetPasswordResult;
```

## Result type

`account.ResetPasswordResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| until_date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountResetPasswordRequestedWait
```

Public access: `miniproto.raw.types.AccountResetPasswordRequestedWait`.

## Result family

[`account.ResetPasswordResult`](/reference/telegram/types/results/account-reset-password-result/)

## Relationships

- Result family: [`account.ResetPasswordResult`](/reference/telegram/types/results/account-reset-password-result/)
- Related constructors: [`account.resetPasswordFailedWait`](/reference/telegram/types/account/reset-password-failed-wait/), [`account.resetPasswordOk`](/reference/telegram/types/account/reset-password-ok/)
- Returned by: [`account.resetPassword()`](/reference/telegram/functions/account/reset-password/)

[Schema sources](/reference/telegram/#provenance)
