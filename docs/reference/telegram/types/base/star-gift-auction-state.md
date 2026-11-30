---
title: "starGiftAuctionState"
description: "Telegram type starGiftAuctionState returning StarGiftAuctionState."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starGiftAuctionState"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x771a4e66"
---

## Signature

```tl
starGiftAuctionState#771a4e66 version:int start_date:int end_date:int min_bid_amount:long bid_levels:Vector<AuctionBidLevel> top_bidders:Vector<long> next_round_at:int last_gift_num:int gifts_left:int current_round:int total_rounds:int rounds:Vector<StarGiftAuctionRound> = StarGiftAuctionState;
```

## Result type

`StarGiftAuctionState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| version | int | — | — |  |
| start_date | int | — | — |  |
| end_date | int | — | — |  |
| min_bid_amount | long | — | — |  |
| bid_levels | Vector<AuctionBidLevel> | — | — |  |
| top_bidders | Vector<long> | — | — |  |
| next_round_at | int | — | — |  |
| last_gift_num | int | — | — |  |
| gifts_left | int | — | — |  |
| current_round | int | — | — |  |
| total_rounds | int | — | — |  |
| rounds | Vector<StarGiftAuctionRound> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StarGiftAuctionState
```

Public access: `miniproto.raw.types.StarGiftAuctionState`.

## Result family

[`StarGiftAuctionState`](/reference/telegram/types/results/star-gift-auction-state/)

## Relationships

- Result family: [`StarGiftAuctionState`](/reference/telegram/types/results/star-gift-auction-state/)
- Related constructors: [`starGiftAuctionStateFinished`](/reference/telegram/types/base/star-gift-auction-state-finished/), [`starGiftAuctionStateNotModified`](/reference/telegram/types/base/star-gift-auction-state-not-modified/)
- Accepted by: [`payments.starGiftAuctionState`](/reference/telegram/types/payments/star-gift-auction-state/), [`starGiftActiveAuctionState`](/reference/telegram/types/base/star-gift-active-auction-state/), [`updateStarGiftAuctionState`](/reference/telegram/types/base/update-star-gift-auction-state/)

[Schema sources](/reference/telegram/#provenance)
