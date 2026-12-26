# payments.starGifts

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gifts/

## Signature

```tl
payments.starGifts#2ed82995 hash:int gifts:Vector<StarGift> chats:Vector<Chat> users:Vector<User> = payments.StarGifts;
```

## Result type

`payments.StarGifts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| gifts | Vector<StarGift> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGifts
```

Public access: `miniproto.raw.types.PaymentsStarGifts`.

## Result family

[`payments.StarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gifts.md)

## Relationships

- Result family: [`payments.StarGifts`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gifts.md)
- Related constructors: [`payments.starGiftsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gifts-not-modified.md)
- Returned by: [`payments.getStarGifts()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-star-gifts.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
