# payments.paymentFormStars

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form-stars/

## Signature

```tl
payments.paymentFormStars#7bf6b15c flags:# form_id:long bot_id:long title:string description:string photo:flags.5?WebDocument invoice:Invoice users:Vector<User> = payments.PaymentForm;
```

## Result type

`payments.PaymentForm`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| form_id | long | — | — |  |
| bot_id | long | — | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| photo | flags.5?WebDocument | flags.5 | — |  |
| invoice | Invoice | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| photo | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentFormStars
```

Public access: `miniproto.raw.types.PaymentsPaymentFormStars`.

## Result family

[`payments.PaymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-form.md)

## Relationships

- Result family: [`payments.PaymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-form.md)
- Related constructors: [`payments.paymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form.md), [`payments.paymentFormStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form-star-gift.md)
- Returned by: [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
