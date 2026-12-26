---
title: "payments.paymentFormStarGift"
description: "Telegram type payments.paymentFormStarGift returning payments.PaymentForm."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.paymentFormStarGift"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb425cfe1"
---

## Signature

```tl
payments.paymentFormStarGift#b425cfe1 form_id:long invoice:Invoice = payments.PaymentForm;
```

## Result type

`payments.PaymentForm`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| form_id | long | — | — |  |
| invoice | Invoice | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentFormStarGift
```

Public access: `miniproto.raw.types.PaymentsPaymentFormStarGift`.

## Result family

[`payments.PaymentForm`](/reference/telegram/types/results/payments-payment-form/)

## Relationships

- Result family: [`payments.PaymentForm`](/reference/telegram/types/results/payments-payment-form/)
- Related constructors: [`payments.paymentForm`](/reference/telegram/types/payments/payment-form/), [`payments.paymentFormStars`](/reference/telegram/types/payments/payment-form-stars/)
- Returned by: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/)

[Schema sources](/reference/telegram/#provenance)
