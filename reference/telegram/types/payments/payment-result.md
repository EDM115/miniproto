# payments.paymentResult

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-result/

## Signature

```tl
payments.paymentResult#4e5f810d updates:Updates = payments.PaymentResult;
```

## Result type

`payments.PaymentResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| updates | Updates | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentResult
```

Public access: `miniproto.raw.types.PaymentsPaymentResult`.

## Result family

[`payments.PaymentResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-result.md)

## Relationships

- Result family: [`payments.PaymentResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-result.md)
- Related constructors: [`payments.paymentVerificationNeeded`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-verification-needed.md)
- Returned by: [`payments.sendPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-payment-form.md), [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
