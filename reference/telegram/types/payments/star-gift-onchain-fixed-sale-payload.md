# payments.starGiftOnchainFixedSalePayload

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-onchain-fixed-sale-payload/

## Signature

```tl
payments.starGiftOnchainFixedSalePayload#82f9c2b7 flags:# sale_address:string messages:Vector<payments.StarGiftOnchainOfferTxMessage> gasless_messages:flags.0?Vector<payments.StarGiftOnchainOfferTxMessage> = payments.StarGiftOnchainSalePayload;
```

## Result type

`payments.StarGiftOnchainSalePayload`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| sale_address | string | — | — |  |
| messages | Vector<payments.StarGiftOnchainOfferTxMessage> | — | — |  |
| gasless_messages | flags.0?Vector<payments.StarGiftOnchainOfferTxMessage> | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| gasless_messages | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftOnchainFixedSalePayload
```

Public access: `miniproto.raw.types.PaymentsStarGiftOnchainFixedSalePayload`.

## Result family

[`payments.StarGiftOnchainSalePayload`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-onchain-sale-payload.md)

## Relationships

- Result family: [`payments.StarGiftOnchainSalePayload`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-onchain-sale-payload.md)
- Related constructors: [`payments.starGiftOnchainSalePayload`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-onchain-sale-payload.md)
- Returned by: [`payments.buyStarGiftOnchain()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/buy-star-gift-onchain.md), [`payments.cancelStarGiftOnchainSale()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/cancel-star-gift-onchain-sale.md), [`payments.updateStarGiftOnchainPrice()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/update-star-gift-onchain-price.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
