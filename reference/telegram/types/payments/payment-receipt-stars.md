# payments.paymentReceiptStars

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-receipt-stars/

## Signature

```tl
payments.paymentReceiptStars#dabbf83a flags:# date:int bot_id:long title:string description:string photo:flags.2?WebDocument invoice:Invoice currency:string total_amount:long transaction_id:string users:Vector<User> = payments.PaymentReceipt;
```

## Result type

`payments.PaymentReceipt`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| date | int | — | — |  |
| bot_id | long | — | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| photo | flags.2?WebDocument | flags.2 | — |  |
| invoice | Invoice | — | — |  |
| currency | string | — | — |  |
| total_amount | long | — | — |  |
| transaction_id | string | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| photo | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentReceiptStars
```

Public access: `miniproto.raw.types.PaymentsPaymentReceiptStars`.

## Result family

[`payments.PaymentReceipt`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-receipt.md)

## Relationships

- Result family: [`payments.PaymentReceipt`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-receipt.md)
- Related constructors: [`payments.paymentReceipt`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-receipt.md)
- Returned by: [`payments.getPaymentReceipt()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-receipt.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
