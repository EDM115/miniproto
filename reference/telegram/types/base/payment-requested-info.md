# paymentRequestedInfo

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/payment-requested-info/

## Signature

```tl
paymentRequestedInfo#909c3f94 flags:# name:flags.0?string phone:flags.1?string email:flags.2?string shipping_address:flags.3?PostAddress = PaymentRequestedInfo;
```

## Result type

`PaymentRequestedInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| name | flags.0?string | flags.0 | — |  |
| phone | flags.1?string | flags.1 | — |  |
| email | flags.2?string | flags.2 | — |  |
| shipping_address | flags.3?PostAddress | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| name | 0 | Controlled by `flags`; present when this bit is set. |
| phone | 1 | Controlled by `flags`; present when this bit is set. |
| email | 2 | Controlled by `flags`; present when this bit is set. |
| shipping_address | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentRequestedInfo
```

Public access: `miniproto.raw.types.PaymentRequestedInfo`.

## Result family

[`PaymentRequestedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payment-requested-info.md)

## Relationships

- Result family: [`PaymentRequestedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/payment-requested-info.md)
- Accepted by: [`payments.validateRequestedInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/validate-requested-info.md), [`messageActionPaymentSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-payment-sent-me.md), [`payments.paymentForm`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-form.md), [`payments.paymentReceipt`](https://edm115.github.io/miniproto/reference/telegram/types/payments/payment-receipt.md), [`payments.savedInfo`](https://edm115.github.io/miniproto/reference/telegram/types/payments/saved-info.md), [`updateBotPrecheckoutQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-precheckout-query.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
