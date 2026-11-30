---
title: "paymentSavedCredentialsCard"
description: "Telegram type paymentSavedCredentialsCard returning PaymentSavedCredentials."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "paymentSavedCredentialsCard"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xcdc27a1f"
---

## Signature

```tl
paymentSavedCredentialsCard#cdc27a1f id:string title:string = PaymentSavedCredentials;
```

## Result type

`PaymentSavedCredentials`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| title | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentSavedCredentialsCard
```

Public access: `miniproto.raw.types.PaymentSavedCredentialsCard`.

## Result family

[`PaymentSavedCredentials`](/reference/telegram/types/results/payment-saved-credentials/)

## Relationships

- Result family: [`PaymentSavedCredentials`](/reference/telegram/types/results/payment-saved-credentials/)
- Accepted by: [`payments.paymentForm`](/reference/telegram/types/payments/payment-form/)

[Schema sources](/reference/telegram/#provenance)
