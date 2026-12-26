---
title: "payments.cancelStarGiftOnchainSale"
description: "Telegram function payments.cancelStarGiftOnchainSale() returning payments.StarGiftOnchainSalePayload."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "payments.cancelStarGiftOnchainSale"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa24f493a"
---

## Signature

```tl
payments.cancelStarGiftOnchainSale#a24f493a slug:string = payments.StarGiftOnchainSalePayload;
```

## Result type

`payments.StarGiftOnchainSalePayload`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PaymentsCancelStarGiftOnchainSale
```

Public access: `miniproto.raw.functions.PaymentsCancelStarGiftOnchainSale`.

## Result family

[`payments.StarGiftOnchainSalePayload`](/reference/telegram/types/results/payments-star-gift-onchain-sale-payload/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`payments.StarGiftOnchainSalePayload`](/reference/telegram/types/results/payments-star-gift-onchain-sale-payload/)
Known selected constructors: [`payments.starGiftOnchainFixedSalePayload`](/reference/telegram/types/payments/star-gift-onchain-fixed-sale-payload/), [`payments.starGiftOnchainSalePayload`](/reference/telegram/types/payments/star-gift-onchain-sale-payload/)

## Related methods

[`payments.buyStarGiftOnchain()`](/reference/telegram/functions/payments/buy-star-gift-onchain/), [`payments.updateStarGiftOnchainPrice()`](/reference/telegram/functions/payments/update-star-gift-onchain-price/)

[Schema sources](/reference/telegram/#provenance)
