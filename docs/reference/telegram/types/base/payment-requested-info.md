---
title: "paymentRequestedInfo"
description: "Telegram type paymentRequestedInfo returning PaymentRequestedInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "paymentRequestedInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x909c3f94"
---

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

[`PaymentRequestedInfo`](/reference/telegram/types/results/payment-requested-info/)

## Relationships

- Result family: [`PaymentRequestedInfo`](/reference/telegram/types/results/payment-requested-info/)
- Accepted by: [`payments.validateRequestedInfo()`](/reference/telegram/functions/payments/validate-requested-info/), [`messageActionPaymentSentMe`](/reference/telegram/types/base/message-action-payment-sent-me/), [`payments.paymentForm`](/reference/telegram/types/payments/payment-form/), [`payments.paymentReceipt`](/reference/telegram/types/payments/payment-receipt/), [`payments.savedInfo`](/reference/telegram/types/payments/saved-info/), [`updateBotPrecheckoutQuery`](/reference/telegram/types/base/update-bot-precheckout-query/)

[Schema sources](/reference/telegram/#provenance)
