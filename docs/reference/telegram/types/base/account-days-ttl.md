---
title: "accountDaysTTL"
description: "Telegram type accountDaysTTL returning AccountDaysTTL."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "accountDaysTTL"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb8d0afdf"
---

## Signature

```tl
accountDaysTTL#b8d0afdf days:int = AccountDaysTTL;
```

## Result type

`AccountDaysTTL`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| days | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountDaysTTL
```

Public access: `miniproto.raw.types.AccountDaysTTL`.

## Result family

[`AccountDaysTTL`](/reference/telegram/types/results/account-days-ttl/)

## Relationships

- Result family: [`AccountDaysTTL`](/reference/telegram/types/results/account-days-ttl/)
- Accepted by: [`account.setAccountTTL()`](/reference/telegram/functions/account/set-account-ttl/)
- Returned by: [`account.getAccountTTL()`](/reference/telegram/functions/account/get-account-ttl/)

[Schema sources](/reference/telegram/#provenance)
