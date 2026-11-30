---
title: "starGiftAuctionRoundExtendable"
description: "Telegram type starGiftAuctionRoundExtendable returning StarGiftAuctionRound."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGiftAuctionRoundExtendable"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x0aa021e5"
---

## Signature

```tl
starGiftAuctionRoundExtendable#0aa021e5 num:int duration:int extend_top:int extend_window:int = StarGiftAuctionRound;
```

## Result type

`StarGiftAuctionRound`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| num | int | — | — |  |
| duration | int | — | — |  |
| extend_top | int | — | — |  |
| extend_window | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import StarGiftAuctionRoundExtendable
```

Public access: `miniproto.raw.types.StarGiftAuctionRoundExtendable`.

## Result family

[`StarGiftAuctionRound`](/reference/telegram/types/results/star-gift-auction-round/)

## Relationships

- Result family: [`StarGiftAuctionRound`](/reference/telegram/types/results/star-gift-auction-round/)
- Related constructors: [`starGiftAuctionRound`](/reference/telegram/types/base/star-gift-auction-round/)
- Accepted by: [`starGiftAuctionState`](/reference/telegram/types/base/star-gift-auction-state/)

[Schema sources](/reference/telegram/#provenance)
