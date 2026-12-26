# payments.paymentVerificationNeeded

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-verification-needed/

## Signature

```tl
payments.paymentVerificationNeeded#d8411139 url:string = payments.PaymentResult;
```

## Result type

`payments.PaymentResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentVerificationNeeded
```

Public access: `miniproto.raw.types.PaymentsPaymentVerificationNeeded`.

## Result family

[`payments.PaymentResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-result.md)

## Relationships

- Result family: [`payments.PaymentResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-result.md)
- Related constructors: [`payments.paymentResult`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-result.md)
- Returned by: [`payments.sendPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-payment-form.md), [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
