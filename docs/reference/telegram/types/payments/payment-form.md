---
title: "payments.paymentForm"
description: "Telegram type payments.paymentForm returning payments.PaymentForm."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.paymentForm"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa0058751"
---

## Signature

```tl
payments.paymentForm#a0058751 flags:# can_save_credentials:flags.2?true password_missing:flags.3?true form_id:long bot_id:long title:string description:string photo:flags.5?WebDocument invoice:Invoice provider_id:long url:string native_provider:flags.4?string native_params:flags.4?DataJSON additional_methods:flags.6?Vector<PaymentFormMethod> saved_info:flags.0?PaymentRequestedInfo saved_credentials:flags.1?Vector<PaymentSavedCredentials> users:Vector<User> = payments.PaymentForm;
```

## Result type

`payments.PaymentForm`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| can_save_credentials | flags.2?true | flags.2 | — |  |
| password_missing | flags.3?true | flags.3 | — |  |
| form_id | long | — | — |  |
| bot_id | long | — | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| photo | flags.5?WebDocument | flags.5 | — |  |
| invoice | Invoice | — | — |  |
| provider_id | long | — | — |  |
| url | string | — | — |  |
| native_provider | flags.4?string | flags.4 | — |  |
| native_params | flags.4?DataJSON | flags.4 | — |  |
| additional_methods | flags.6?Vector<PaymentFormMethod> | flags.6 | — |  |
| saved_info | flags.0?PaymentRequestedInfo | flags.0 | — |  |
| saved_credentials | flags.1?Vector<PaymentSavedCredentials> | flags.1 | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_save_credentials | 2 | Controlled by `flags`; present when this bit is set. |
| password_missing | 3 | Controlled by `flags`; present when this bit is set. |
| photo | 5 | Controlled by `flags`; present when this bit is set. |
| native_provider | 4 | Controlled by `flags`; present when this bit is set. |
| native_params | 4 | Controlled by `flags`; present when this bit is set. |
| additional_methods | 6 | Controlled by `flags`; present when this bit is set. |
| saved_info | 0 | Controlled by `flags`; present when this bit is set. |
| saved_credentials | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentForm
```

Public access: `miniproto.raw.types.PaymentsPaymentForm`.

## Result family

[`payments.PaymentForm`](/reference/telegram/types/results/payments-payment-form/)

## Relationships

- Result family: [`payments.PaymentForm`](/reference/telegram/types/results/payments-payment-form/)
- Related constructors: [`payments.paymentFormStarGift`](/reference/telegram/types/payments/payment-form-star-gift/), [`payments.paymentFormStars`](/reference/telegram/types/payments/payment-form-stars/)
- Returned by: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/)

[Schema sources](/reference/telegram/#provenance)
