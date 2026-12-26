# payments.starGiftActiveAuctions

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-active-auctions/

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

[`payments.StarGiftActiveAuctions`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-active-auctions.md)

## Relationships

- Result family: [`payments.StarGiftActiveAuctions`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-active-auctions.md)
- Related constructors: [`payments.starGiftActiveAuctionsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-active-auctions-not-modified.md)
- Returned by: [`payments.getStarGiftActiveAuctions()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-active-auctions.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
