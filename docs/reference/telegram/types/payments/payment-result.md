---
title: "payments.paymentResult"
description: "Telegram type payments.paymentResult returning payments.PaymentResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.paymentResult"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4e5f810d"
---

## Signature

```tl
payments.paymentResult#4e5f810d updates:Updates = payments.PaymentResult;
```

## Result type

`payments.PaymentResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| updates | Updates | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentResult
```

Public access: `miniproto.raw.types.PaymentsPaymentResult`.

## Result family

[`payments.PaymentResult`](/reference/telegram/types/results/payments-payment-result/)

## Relationships

- Result family: [`payments.PaymentResult`](/reference/telegram/types/results/payments-payment-result/)
- Related constructors: [`payments.paymentVerificationNeeded`](/reference/telegram/types/payments/payment-verification-needed/)
- Returned by: [`payments.sendPaymentForm()`](/reference/telegram/functions/payments/send-payment-form/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/)

[Schema sources](/reference/telegram/#provenance)
