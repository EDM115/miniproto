# starGiftAuctionStateFinished

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-auction-state-finished/

## Signature

```tl
starGiftAuctionStateFinished#972dabbf flags:# start_date:int end_date:int average_price:long listed_count:flags.0?int fragment_listed_count:flags.1?int fragment_listed_url:flags.1?string = StarGiftAuctionState;
```

## Result type

`StarGiftAuctionState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| start_date | int | — | — |  |
| end_date | int | — | — |  |
| average_price | long | — | — |  |
| listed_count | flags.0?int | flags.0 | — |  |
| fragment_listed_count | flags.1?int | flags.1 | — |  |
| fragment_listed_url | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| listed_count | 0 | Controlled by `flags`; present when this bit is set. |
| fragment_listed_count | 1 | Controlled by `flags`; present when this bit is set. |
| fragment_listed_url | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarGiftAuctionStateFinished
```

Public access: `miniproto.raw.types.StarGiftAuctionStateFinished`.

## Result family

[`StarGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-auction-state.md)

## Relationships

- Result family: [`StarGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-auction-state.md)
- Related constructors: [`starGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-auction-state.md), [`starGiftAuctionStateNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-auction-state-not-modified.md)
- Accepted by: [`payments.starGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-auction-state.md), [`starGiftActiveAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-active-auction-state.md), [`updateStarGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-star-gift-auction-state.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
