# payments.paymentReceipt

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-receipt/

## Signature

```tl
payments.paymentReceipt#70c4fe03 flags:# date:int bot_id:long provider_id:long title:string description:string photo:flags.2?WebDocument invoice:Invoice info:flags.0?PaymentRequestedInfo shipping:flags.1?ShippingOption tip_amount:flags.3?long currency:string total_amount:long credentials_title:string users:Vector<User> = payments.PaymentReceipt;
```

## Result type

`payments.PaymentReceipt`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| date | int | — | — |  |
| bot_id | long | — | — |  |
| provider_id | long | — | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| photo | flags.2?WebDocument | flags.2 | — |  |
| invoice | Invoice | — | — |  |
| info | flags.0?PaymentRequestedInfo | flags.0 | — |  |
| shipping | flags.1?ShippingOption | flags.1 | — |  |
| tip_amount | flags.3?long | flags.3 | — |  |
| currency | string | — | — |  |
| total_amount | long | — | — |  |
| credentials_title | string | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| photo | 2 | Controlled by `flags`; present when this bit is set. |
| info | 0 | Controlled by `flags`; present when this bit is set. |
| shipping | 1 | Controlled by `flags`; present when this bit is set. |
| tip_amount | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsPaymentReceipt
```

Public access: `miniproto.raw.types.PaymentsPaymentReceipt`.

## Result family

[`payments.PaymentReceipt`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-receipt.md)

## Relationships

- Result family: [`payments.PaymentReceipt`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-payment-receipt.md)
- Related constructors: [`payments.paymentReceiptStars`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-receipt-stars.md)
- Returned by: [`payments.getPaymentReceipt()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-receipt.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
