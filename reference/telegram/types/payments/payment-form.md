# payments.paymentForm

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form/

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

[`payments.PaymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-form.md)

## Relationships

- Result family: [`payments.PaymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-form.md)
- Related constructors: [`payments.paymentFormStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form-star-gift.md), [`payments.paymentFormStars`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form-stars.md)
- Returned by: [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
