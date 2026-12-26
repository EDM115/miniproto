---
title: "payments.sendStarGiftOnchainOffer"
description: "Telegram function payments.sendStarGiftOnchainOffer() returning payments.StarGiftOnchainOfferTx."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.sendStarGiftOnchainOffer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb57d903e"
---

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

[`payments.StarGiftOnchainOfferTx`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.StarGiftOnchainOfferTx`](/reference/telegram/types/results/payments-star-gift-onchain-offer-tx/)
Known selected constructors: [`payments.starGiftOnchainOfferTx`](/reference/telegram/types/payments/star-gift-onchain-offer-tx/)

## Related methods

[`payments.acceptStarGiftOnchainOffer()`](/reference/telegram/functions/payments/accept-star-gift-onchain-offer/), [`payments.cancelStarGiftOnchainOffer()`](/reference/telegram/functions/payments/cancel-star-gift-onchain-offer/)

[Schema sources](/reference/telegram/#provenance)
