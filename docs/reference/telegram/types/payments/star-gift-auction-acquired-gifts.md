---
title: "payments.starGiftAuctionAcquiredGifts"
description: "Telegram type payments.starGiftAuctionAcquiredGifts returning payments.StarGiftAuctionAcquiredGifts."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftAuctionAcquiredGifts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7d5bd1f0"
---

## Signature

```tl
payments.starGiftAuctionAcquiredGifts#7d5bd1f0 gifts:Vector<StarGiftAuctionAcquiredGift> users:Vector<User> chats:Vector<Chat> = payments.StarGiftAuctionAcquiredGifts;
```

## Result type

`payments.StarGiftAuctionAcquiredGifts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| gifts | Vector<StarGiftAuctionAcquiredGift> | — | — |  |
| users | Vector<User> | — | — |  |
| chats | Vector<Chat> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftAuctionAcquiredGifts
```

Public access: `miniproto.raw.types.PaymentsStarGiftAuctionAcquiredGifts`.

## Result family

[`payments.StarGiftAuctionAcquiredGifts`](/reference/telegram/types/results/payments-star-gift-auction-acquired-gifts/)

## Relationships

- Result family: [`payments.StarGiftAuctionAcquiredGifts`](/reference/telegram/types/results/payments-star-gift-auction-acquired-gifts/)
- Returned by: [`payments.getStarGiftAuctionAcquiredGifts()`](/reference/telegram/functions/payments/get-star-gift-auction-acquired-gifts/)

[Schema sources](/reference/telegram/#provenance)
