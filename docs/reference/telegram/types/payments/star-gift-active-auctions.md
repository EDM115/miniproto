---
title: "payments.starGiftActiveAuctions"
description: "Telegram type payments.starGiftActiveAuctions returning payments.StarGiftActiveAuctions."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.starGiftActiveAuctions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xaef6abbc"
---

## Signature

```tl
payments.starGiftActiveAuctions#aef6abbc auctions:Vector<StarGiftActiveAuctionState> users:Vector<User> chats:Vector<Chat> = payments.StarGiftActiveAuctions;
```

## Result type

`payments.StarGiftActiveAuctions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| auctions | Vector<StarGiftActiveAuctionState> | — | — |  |
| users | Vector<User> | — | — |  |
| chats | Vector<Chat> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftActiveAuctions
```

Public access: `miniproto.raw.types.PaymentsStarGiftActiveAuctions`.

## Result family

[`payments.StarGiftActiveAuctions`](/reference/telegram/types/results/payments-star-gift-active-auctions/)

## Relationships

- Result family: [`payments.StarGiftActiveAuctions`](/reference/telegram/types/results/payments-star-gift-active-auctions/)
- Related constructors: [`payments.starGiftActiveAuctionsNotModified`](/reference/telegram/types/payments/star-gift-active-auctions-not-modified/)
- Returned by: [`payments.getStarGiftActiveAuctions()`](/reference/telegram/functions/payments/get-star-gift-active-auctions/)

[Schema sources](/reference/telegram/#provenance)
