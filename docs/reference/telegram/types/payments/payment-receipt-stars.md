---
title: "payments.paymentReceiptStars"
description: "Telegram type payments.paymentReceiptStars returning payments.PaymentReceipt."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.paymentReceiptStars"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdabbf83a"
---

## Signature

```tl
payments.paymentReceiptStars#dabbf83a flags:# date:int bot_id:long title:string description:string photo:flags.2?WebDocument invoice:Invoice currency:string total_amount:long transaction_id:string users:Vector<User> = payments.PaymentReceipt;
```

## Result type

`payments.PaymentReceipt`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| date | int | — | — |  |
| bot_id | long | — | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| photo | flags.2?WebDocument | flags.2 | — |  |
| invoice | Invoice | — | — |  |
| currency | string | — | — |  |
| total_amount | long | — | — |  |
| transaction_id | string | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| photo | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentReceiptStars
```

Public access: `miniproto.raw.types.PaymentsPaymentReceiptStars`.

## Result family

[`payments.PaymentReceipt`](/reference/telegram/types/results/payments-payment-receipt/)

## Relationships

- Result family: [`payments.PaymentReceipt`](/reference/telegram/types/results/payments-payment-receipt/)
- Related constructors: [`payments.paymentReceipt`](/reference/telegram/types/payments/payment-receipt/)
- Returned by: [`payments.getPaymentReceipt()`](/reference/telegram/functions/payments/get-payment-receipt/)

[Schema sources](/reference/telegram/#provenance)
