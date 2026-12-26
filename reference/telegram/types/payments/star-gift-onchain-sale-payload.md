# payments.starGiftOnchainSalePayload

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-onchain-sale-payload/

## Signature

```tl
payments.starGiftOnchainSalePayload#3d1356f0 flags:# gasless_available:flags.0?true nft_address:string amount:long payload:bytes = payments.StarGiftOnchainSalePayload;
```

## Result type

`payments.StarGiftOnchainSalePayload`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| gasless_available | flags.0?true | flags.0 | — |  |
| nft_address | string | — | — |  |
| amount | long | — | — |  |
| payload | bytes | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| gasless_available | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftOnchainSalePayload
```

Public access: `miniproto.raw.types.PaymentsStarGiftOnchainSalePayload`.

## Result family

[`payments.StarGiftOnchainSalePayload`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-onchain-sale-payload.md)

## Relationships

- Result family: [`payments.StarGiftOnchainSalePayload`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-onchain-sale-payload.md)
- Related constructors: [`payments.starGiftOnchainFixedSalePayload`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-onchain-fixed-sale-payload.md)
- Returned by: [`payments.buyStarGiftOnchain()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/buy-star-gift-onchain.md), [`payments.cancelStarGiftOnchainSale()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/cancel-star-gift-onchain-sale.md), [`payments.updateStarGiftOnchainPrice()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/update-star-gift-onchain-price.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
