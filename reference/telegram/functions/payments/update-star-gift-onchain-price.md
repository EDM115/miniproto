# payments.updateStarGiftOnchainPrice()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/update-star-gift-onchain-price/

## Signature

```tl
payments.updateStarGiftOnchainPrice#c240e3cf slug:string amount:long = payments.StarGiftOnchainSalePayload;
```

## Result type

`payments.StarGiftOnchainSalePayload`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |
| amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsUpdateStarGiftOnchainPrice
```

Public access: `miniproto.raw.functions.PaymentsUpdateStarGiftOnchainPrice`.

## Result family

[`payments.StarGiftOnchainSalePayload`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-onchain-sale-payload.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.StarGiftOnchainSalePayload`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-onchain-sale-payload.md)
Known selected constructors: [`payments.starGiftOnchainFixedSalePayload`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-onchain-fixed-sale-payload.md), [`payments.starGiftOnchainSalePayload`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-onchain-sale-payload.md)

## Related methods

[`payments.buyStarGiftOnchain()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/buy-star-gift-onchain.md), [`payments.cancelStarGiftOnchainSale()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/cancel-star-gift-onchain-sale.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
