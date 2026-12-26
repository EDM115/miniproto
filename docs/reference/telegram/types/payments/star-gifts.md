---
title: "payments.starGifts"
description: "Telegram type payments.starGifts returning payments.StarGifts."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGifts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2ed82995"
---

## Signature

```tl
payments.starGifts#2ed82995 hash:int gifts:Vector<StarGift> chats:Vector<Chat> users:Vector<User> = payments.StarGifts;
```

## Result type

`payments.StarGifts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| gifts | Vector<StarGift> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGifts
```

Public access: `miniproto.raw.types.PaymentsStarGifts`.

## Result family

[`payments.StarGifts`](/reference/telegram/types/results/payments-star-gifts/)

## Relationships

- Result family: [`payments.StarGifts`](/reference/telegram/types/results/payments-star-gifts/)
- Related constructors: [`payments.starGiftsNotModified`](/reference/telegram/types/payments/star-gifts-not-modified/)
- Returned by: [`payments.getStarGifts()`](/reference/telegram/functions/payments/get-star-gifts/)

[Schema sources](/reference/telegram/#provenance)
