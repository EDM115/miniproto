---
title: "shippingOption"
description: "Telegram type shippingOption returning ShippingOption."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "shippingOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb6213cdf"
---

## Signature

```tl
shippingOption#b6213cdf id:string title:string prices:Vector<LabeledPrice> = ShippingOption;
```

## Result type

`ShippingOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| title | string | — | — |  |
| prices | Vector<LabeledPrice> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ShippingOption
```

Public access: `miniproto.raw.types.ShippingOption`.

## Result family

[`ShippingOption`](/reference/telegram/types/results/shipping-option/)

## Relationships

- Result family: [`ShippingOption`](/reference/telegram/types/results/shipping-option/)
- Accepted by: [`messages.setBotShippingResults()`](/reference/telegram/functions/messages/set-bot-shipping-results/), [`payments.paymentReceipt`](/reference/telegram/types/payments/payment-receipt/), [`payments.validatedRequestedInfo`](/reference/telegram/types/payments/validated-requested-info/)

[Schema sources](/reference/telegram/#provenance)
