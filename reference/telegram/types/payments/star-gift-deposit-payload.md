# payments.starGiftDepositPayload

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-deposit-payload/

## Signature

```tl
payments.starGiftDepositPayload#725bb4eb nft_address:string payload:bytes amount:long = payments.StarGiftDepositPayload;
```

## Result type

`payments.StarGiftDepositPayload`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| nft_address | string | — | — |  |
| payload | bytes | — | — |  |
| amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftDepositPayload
```

Public access: `miniproto.raw.types.PaymentsStarGiftDepositPayload`.

## Result family

[`payments.StarGiftDepositPayload`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-deposit-payload.md)

## Relationships

- Result family: [`payments.StarGiftDepositPayload`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-deposit-payload.md)
- Returned by: [`payments.depositStarGift()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/deposit-star-gift.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
