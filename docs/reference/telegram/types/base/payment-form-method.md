---
title: "paymentFormMethod"
description: "Telegram type paymentFormMethod returning PaymentFormMethod."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "paymentFormMethod"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x88f8f21b"
---

## Signature

```tl
paymentFormMethod#88f8f21b url:string title:string = PaymentFormMethod;
```

## Result type

`PaymentFormMethod`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| title | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentFormMethod
```

Public access: `miniproto.raw.types.PaymentFormMethod`.

## Result family

[`PaymentFormMethod`](/reference/telegram/types/results/payment-form-method/)

## Relationships

- Result family: [`PaymentFormMethod`](/reference/telegram/types/results/payment-form-method/)
- Accepted by: [`payments.paymentForm`](/reference/telegram/types/payments/payment-form/)

[Schema sources](/reference/telegram/#provenance)
