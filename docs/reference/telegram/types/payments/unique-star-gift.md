---
title: "payments.uniqueStarGift"
description: "Telegram type payments.uniqueStarGift returning payments.UniqueStarGift."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.uniqueStarGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x416c56e8"
---

## Signature

```tl
payments.uniqueStarGift#416c56e8 gift:StarGift chats:Vector<Chat> users:Vector<User> = payments.UniqueStarGift;
```

## Result type

`payments.UniqueStarGift`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| gift | StarGift | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsUniqueStarGift
```

Public access: `miniproto.raw.types.PaymentsUniqueStarGift`.

## Result family

[`payments.UniqueStarGift`](/reference/telegram/types/results/payments-unique-star-gift/)

## Relationships

- Result family: [`payments.UniqueStarGift`](/reference/telegram/types/results/payments-unique-star-gift/)
- Returned by: [`payments.getUniqueStarGift()`](/reference/telegram/functions/payments/get-unique-star-gift/)

[Schema sources](/reference/telegram/#provenance)
