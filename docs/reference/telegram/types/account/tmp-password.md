---
title: "account.tmpPassword"
description: "Telegram type account.tmpPassword returning account.TmpPassword."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.tmpPassword"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdb64fd34"
---

## Signature

```tl
account.tmpPassword#db64fd34 tmp_password:bytes valid_until:int = account.TmpPassword;
```

## Result type

`account.TmpPassword`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| tmp_password | bytes | — | — |  |
| valid_until | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountTmpPassword
```

Public access: `miniproto.raw.types.AccountTmpPassword`.

## Result family

[`account.TmpPassword`](/reference/telegram/types/results/account-tmp-password/)

## Relationships

- Result family: [`account.TmpPassword`](/reference/telegram/types/results/account-tmp-password/)
- Returned by: [`account.getTmpPassword()`](/reference/telegram/functions/account/get-tmp-password/)

[Schema sources](/reference/telegram/#provenance)
