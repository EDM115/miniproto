# paymentCharge

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/payment-charge/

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

[`PaymentCharge`](https://edm115.github.io/miniproto/reference/telegram/types/results/payment-charge.md)

## Relationships

- Result family: [`PaymentCharge`](https://edm115.github.io/miniproto/reference/telegram/types/results/payment-charge.md)
- Accepted by: [`messageActionPaymentRefunded`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-payment-refunded.md), [`messageActionPaymentSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-payment-sent-me.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
