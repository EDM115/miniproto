---
title: "payments.savedStarGifts"
description: "Telegram type payments.savedStarGifts returning payments.SavedStarGifts."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.savedStarGifts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x95f389b1"
---

## Signature

```tl
payments.savedStarGifts#95f389b1 flags:# count:int chat_notifications_enabled:flags.1?Bool gifts:Vector<SavedStarGift> next_offset:flags.0?string chats:Vector<Chat> users:Vector<User> = payments.SavedStarGifts;
```

## Result type

`payments.SavedStarGifts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| count | int | — | — |  |
| chat_notifications_enabled | flags.1?Bool | flags.1 | — |  |
| gifts | Vector<SavedStarGift> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| chat_notifications_enabled | 1 | Controlled by `flags`; present when this bit is set. |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsSavedStarGifts
```

Public access: `miniproto.raw.types.PaymentsSavedStarGifts`.

## Result family

[`payments.SavedStarGifts`](/reference/telegram/types/results/payments-saved-star-gifts/)

## Relationships

- Result family: [`payments.SavedStarGifts`](/reference/telegram/types/results/payments-saved-star-gifts/)
- Returned by: [`payments.getCraftStarGifts()`](/reference/telegram/functions/payments/get-craft-star-gifts/), [`payments.getSavedStarGift()`](/reference/telegram/functions/payments/get-saved-star-gift/), [`payments.getSavedStarGifts()`](/reference/telegram/functions/payments/get-saved-star-gifts/)

[Schema sources](/reference/telegram/#provenance)
