---
title: "account.takeout"
description: "Telegram type account.takeout returning account.Takeout."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.takeout"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4dba4501"
---

## Signature

```tl
account.takeout#4dba4501 id:long = account.Takeout;
```

## Result type

`account.Takeout`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountTakeout
```

Public access: `miniproto.raw.types.AccountTakeout`.

## Result family

[`account.Takeout`](/reference/telegram/types/results/account-takeout/)

## Relationships

- Result family: [`account.Takeout`](/reference/telegram/types/results/account-takeout/)
- Returned by: [`account.initTakeoutSession()`](/reference/telegram/functions/account/init-takeout-session/)

[Schema sources](/reference/telegram/#provenance)
