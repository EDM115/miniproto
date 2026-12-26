# payments.cancelStarGiftOnchainOffer()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/cancel-star-gift-onchain-offer/

## Signature

```tl
payments.cancelStarGiftOnchainOffer#1c12babc offer_msg_id:int = payments.StarGiftOnchainOfferTx;
```

## Result type

`payments.StarGiftOnchainOfferTx`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offer_msg_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsCancelStarGiftOnchainOffer
```

Public access: `miniproto.raw.functions.PaymentsCancelStarGiftOnchainOffer`.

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

[`payments.acceptStarGiftOnchainOffer()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/accept-star-gift-onchain-offer.md), [`payments.sendStarGiftOnchainOffer()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-star-gift-onchain-offer.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
