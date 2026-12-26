---
title: "payments.starGiftAuctionState"
description: "Telegram type payments.starGiftAuctionState returning payments.StarGiftAuctionState."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftAuctionState"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6b39f4ec"
---

## Signature

```tl
payments.starGiftAuctionState#6b39f4ec gift:StarGift state:StarGiftAuctionState user_state:StarGiftAuctionUserState timeout:int users:Vector<User> chats:Vector<Chat> = payments.StarGiftAuctionState;
```

## Result type

`payments.StarGiftAuctionState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| gift | StarGift | — | — |  |
| state | StarGiftAuctionState | — | — |  |
| user_state | StarGiftAuctionUserState | — | — |  |
| timeout | int | — | — |  |
| users | Vector<User> | — | — |  |
| chats | Vector<Chat> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftAuctionState
```

Public access: `miniproto.raw.types.PaymentsStarGiftAuctionState`.

## Result family

[`payments.StarGiftAuctionState`](/reference/telegram/types/results/payments-star-gift-auction-state/)

## Relationships

- Result family: [`payments.StarGiftAuctionState`](/reference/telegram/types/results/payments-star-gift-auction-state/)
- Returned by: [`payments.getStarGiftAuctionState()`](/reference/telegram/functions/payments/get-star-gift-auction-state/)

[Schema sources](/reference/telegram/#provenance)
