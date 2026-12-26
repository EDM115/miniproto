# payments.sendStarGiftOnchainOffer()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-star-gift-onchain-offer/

## Signature

```tl
payments.sendStarGiftOnchainOffer#b57d903e slug:string amount:long duration:int random_id:long = payments.StarGiftOnchainOfferTx;
```

## Result type

`payments.StarGiftOnchainOfferTx`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |
| amount | long | — | — |  |
| duration | int | — | — |  |
| random_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsSendStarGiftOnchainOffer
```

Public access: `miniproto.raw.functions.PaymentsSendStarGiftOnchainOffer`.

## Result family

[`payments.StarGiftOnchainOfferTx`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-onchain-offer-tx.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.StarGiftOnchainOfferTx`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-onchain-offer-tx.md)
Known selected constructors: [`payments.starGiftOnchainOfferTx`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-onchain-offer-tx.md)

## Related methods

[`payments.acceptStarGiftOnchainOffer()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/accept-star-gift-onchain-offer.md), [`payments.cancelStarGiftOnchainOffer()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/cancel-star-gift-onchain-offer.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
