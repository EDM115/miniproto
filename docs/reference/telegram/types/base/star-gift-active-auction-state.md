---
title: "starGiftActiveAuctionState"
description: "Telegram type starGiftActiveAuctionState returning StarGiftActiveAuctionState."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGiftActiveAuctionState"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xd31bc45d"
---

## Signature

```tl
starGiftActiveAuctionState#d31bc45d gift:StarGift state:StarGiftAuctionState user_state:StarGiftAuctionUserState = StarGiftActiveAuctionState;
```

## Result type

`StarGiftActiveAuctionState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| gift | StarGift | — | — |  |
| state | StarGiftAuctionState | — | — |  |
| user_state | StarGiftAuctionUserState | — | — |  |

## Python binding

```python
from miniproto.raw.types import StarGiftActiveAuctionState
```

Public access: `miniproto.raw.types.StarGiftActiveAuctionState`.

## Result family

[`StarGiftActiveAuctionState`](/reference/telegram/types/results/star-gift-active-auction-state/)

## Relationships

- Result family: [`StarGiftActiveAuctionState`](/reference/telegram/types/results/star-gift-active-auction-state/)
- Accepted by: [`payments.starGiftActiveAuctions`](/reference/telegram/types/payments/star-gift-active-auctions/)

[Schema sources](/reference/telegram/#provenance)
