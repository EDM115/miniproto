# starGiftAuctionAcquiredGift

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-auction-acquired-gift/

## Signature

```tl
starGiftAuctionAcquiredGift#42b00348 flags:# name_hidden:flags.0?true peer:Peer date:int bid_amount:long round:int pos:int message:flags.1?TextWithEntities gift_num:flags.2?int = StarGiftAuctionAcquiredGift;
```

## Result type

`StarGiftAuctionAcquiredGift`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| name_hidden | flags.0?true | flags.0 | — |  |
| peer | Peer | — | — |  |
| date | int | — | — |  |
| bid_amount | long | — | — |  |
| round | int | — | — |  |
| pos | int | — | — |  |
| message | flags.1?TextWithEntities | flags.1 | — |  |
| gift_num | flags.2?int | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| name_hidden | 0 | Controlled by `flags`; present when this bit is set. |
| message | 1 | Controlled by `flags`; present when this bit is set. |
| gift_num | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StarGiftAuctionAcquiredGift
```

Public access: `miniproto.raw.types.StarGiftAuctionAcquiredGift`.

## Result family

[`StarGiftAuctionAcquiredGift`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-auction-acquired-gift.md)

## Relationships

- Result family: [`StarGiftAuctionAcquiredGift`](https://edm115.github.io/miniproto/reference/telegram/types/results/star-gift-auction-acquired-gift.md)
- Accepted by: [`payments.starGiftAuctionAcquiredGifts`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-auction-acquired-gifts.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
