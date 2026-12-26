# payments.starGiftAuctionState

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-auction-state/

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

[`payments.StarGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-auction-state.md)

## Relationships

- Result family: [`payments.StarGiftAuctionState`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-auction-state.md)
- Returned by: [`payments.getStarGiftAuctionState()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gift-auction-state.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
