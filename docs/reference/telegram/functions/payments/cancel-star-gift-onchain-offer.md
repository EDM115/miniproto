---
title: "payments.cancelStarGiftOnchainOffer"
description: "Telegram function payments.cancelStarGiftOnchainOffer() returning payments.StarGiftOnchainOfferTx."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.cancelStarGiftOnchainOffer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1c12babc"
---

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

[`payments.StarGiftOnchainOfferTx`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.StarGiftOnchainOfferTx`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx/)
Known selected constructors: [`payments.starGiftOnchainOfferTx`](/reference/telegram/types/payments/star-gift-onchain-offer-tx/)

## Related methods

[`payments.acceptStarGiftOnchainOffer()`](/reference/telegram/functions/payments/accept-star-gift-onchain-offer/), [`payments.sendStarGiftOnchainOffer()`](/reference/telegram/functions/payments/send-star-gift-onchain-offer/)

[Schema sources](/reference/telegram/#provenance)
