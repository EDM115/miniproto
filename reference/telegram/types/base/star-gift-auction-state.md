# starGiftAuctionState

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-auction-state/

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

[`StarGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-auction-state.md)

## Relationships

- Result family: [`StarGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-auction-state.md)
- Related constructors: [`starGiftAuctionStateFinished`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-auction-state-finished.md), [`starGiftAuctionStateNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-auction-state-not-modified.md)
- Accepted by: [`payments.starGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-auction-state.md), [`starGiftActiveAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-active-auction-state.md), [`updateStarGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-star-gift-auction-state.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
