---
title: "payments.paymentReceipt"
description: "Telegram type payments.paymentReceipt returning payments.PaymentReceipt."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.paymentReceipt"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0x70c4fe03"
---

## Signature

```tl
payments.paymentReceipt#70c4fe03 flags:# date:int bot_id:long provider_id:long title:string description:string photo:flags.2?WebDocument invoice:Invoice info:flags.0?PaymentRequestedInfo shipping:flags.1?ShippingOption tip_amount:flags.3?long currency:string total_amount:long credentials_title:string users:Vector<User> = payments.PaymentReceipt;
```

## Result type

`payments.PaymentReceipt`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| date | int | — | — |  |
| bot_id | long | — | — |  |
| provider_id | long | — | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| photo | flags.2?WebDocument | flags.2 | — |  |
| invoice | Invoice | — | — |  |
| info | flags.0?PaymentRequestedInfo | flags.0 | — |  |
| shipping | flags.1?ShippingOption | flags.1 | — |  |
| tip_amount | flags.3?long | flags.3 | — |  |
| currency | string | — | — |  |
| total_amount | long | — | — |  |
| credentials_title | string | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| photo | 2 | Controlled by `flags`; present when this bit is set. |
| info | 0 | Controlled by `flags`; present when this bit is set. |
| shipping | 1 | Controlled by `flags`; present when this bit is set. |
| tip_amount | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentReceipt
```

Public access: `miniproto.raw.types.PaymentsPaymentReceipt`.

## Result family

[`payments.PaymentReceipt`](/reference/telegram/types/results/payments-payment-receipt/)

## Relationships

- Result family: [`payments.PaymentReceipt`](/reference/telegram/types/results/payments-payment-receipt/)
- Related constructors: [`payments.paymentReceiptStars`](/reference/telegram/types/payments/payment-receipt-stars/)
- Returned by: [`payments.getPaymentReceipt()`](/reference/telegram/functions/payments/get-payment-receipt/)

[Schema sources](/reference/telegram/#provenance)
