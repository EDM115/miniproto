---
title: "payments.paymentVerificationNeeded"
description: "Telegram type payments.paymentVerificationNeeded returning payments.PaymentResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.paymentVerificationNeeded"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd8411139"
---

## Signature

```tl
payments.paymentVerificationNeeded#d8411139 url:string = payments.PaymentResult;
```

## Result type

`payments.PaymentResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentVerificationNeeded
```

Public access: `miniproto.raw.types.PaymentsPaymentVerificationNeeded`.

## Result family

[`payments.PaymentResult`](/reference/telegram/types/results/payments-payment-result/)

## Relationships

- Result family: [`payments.PaymentResult`](/reference/telegram/types/results/payments-payment-result/)
- Related constructors: [`payments.paymentResult`](/reference/telegram/types/payments/payment-result/)
- Returned by: [`payments.sendPaymentForm()`](/reference/telegram/functions/payments/send-payment-form/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

[Schema sources](/reference/telegram/#provenance)
