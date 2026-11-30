---
title: "paymentCharge"
description: "Telegram type paymentCharge returning PaymentCharge."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "paymentCharge"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xea02c27e"
---

## Signature

```tl
paymentCharge#ea02c27e id:string provider_charge_id:string = PaymentCharge;
```

## Result type

`PaymentCharge`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| provider_charge_id | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentCharge
```

Public access: `miniproto.raw.types.PaymentCharge`.

## Result family

[`PaymentCharge`](/reference/telegram/types/results/payment-charge/)

## Relationships

- Result family: [`PaymentCharge`](/reference/telegram/types/results/payment-charge/)
- Accepted by: [`messageActionPaymentRefunded`](/reference/telegram/types/base/message-action-payment-refunded/), [`messageActionPaymentSentMe`](/reference/telegram/types/base/message-action-payment-sent-me/)

[Schema sources](/reference/telegram/#provenance)
