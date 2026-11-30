---
title: "auctionBidLevel"
description: "Telegram type auctionBidLevel returning AuctionBidLevel."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auctionBidLevel"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x310240cc"
---

## Signature

```tl
auctionBidLevel#310240cc pos:int amount:long date:int = AuctionBidLevel;
```

## Result type

`AuctionBidLevel`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| pos | int | — | — |  |
| amount | long | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuctionBidLevel
```

Public access: `miniproto.raw.types.AuctionBidLevel`.

## Result family

[`AuctionBidLevel`](/reference/telegram/types/results/auction-bid-level/)

## Relationships

- Result family: [`AuctionBidLevel`](/reference/telegram/types/results/auction-bid-level/)
- Accepted by: [`starGiftAuctionState`](/reference/telegram/types/base/star-gift-auction-state/)

[Schema sources](/reference/telegram/#provenance)
