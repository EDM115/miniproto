# payments.paymentFormStarGift

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form-star-gift/

## Signature

```tl
payments.paymentFormStarGift#b425cfe1 form_id:long invoice:Invoice = payments.PaymentForm;
```

## Result type

`payments.PaymentForm`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| form_id | long | — | — |  |
| invoice | Invoice | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentFormStarGift
```

Public access: `miniproto.raw.types.PaymentsPaymentFormStarGift`.

## Result family

[`payments.PaymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-form.md)

## Relationships

- Result family: [`payments.PaymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-form.md)
- Related constructors: [`payments.paymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form.md), [`payments.paymentFormStars`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form-stars.md)
- Returned by: [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
