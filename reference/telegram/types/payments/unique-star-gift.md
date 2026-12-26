# payments.uniqueStarGift

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/unique-star-gift/

## Signature

```tl
payments.uniqueStarGift#416c56e8 gift:StarGift chats:Vector<Chat> users:Vector<User> = payments.UniqueStarGift;
```

## Result type

`payments.UniqueStarGift`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| gift | StarGift | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsUniqueStarGift
```

Public access: `miniproto.raw.types.PaymentsUniqueStarGift`.

## Result family

[`payments.UniqueStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-unique-star-gift.md)

## Relationships

- Result family: [`payments.UniqueStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-unique-star-gift.md)
- Returned by: [`payments.getUniqueStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-unique-star-gift.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
