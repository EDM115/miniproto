---
title: "inputStorePaymentAuthCode"
description: "Telegram type inputStorePaymentAuthCode returning InputStorePaymentPurpose."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputStorePaymentAuthCode"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3fc18057"
---

## Signature

```tl
inputStorePaymentAuthCode#3fc18057 flags:# restore:flags.0?true phone_number:string phone_code_hash:string premium_days:int currency:string amount:long = InputStorePaymentPurpose;
```

## Result type

`InputStorePaymentPurpose`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| restore | flags.0?true | flags.0 | — |  |
| phone_number | string | — | — |  |
| phone_code_hash | string | — | — |  |
| premium_days | int | — | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| restore | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputStorePaymentAuthCode
```

Public access: `miniproto.raw.types.InputStorePaymentAuthCode`.

## Result family

[`InputStorePaymentPurpose`](/reference/telegram/types/results/input-store-payment-purpose/)

## Relationships

- Result family: [`InputStorePaymentPurpose`](/reference/telegram/types/results/input-store-payment-purpose/)
- Related constructors: [`inputStorePaymentGiftPremium`](/reference/telegram/types/base/input-store-payment-gift-premium/), [`inputStorePaymentPremiumGiftCode`](/reference/telegram/types/base/input-store-payment-premium-gift-code/), [`inputStorePaymentPremiumGiveaway`](/reference/telegram/types/base/input-store-payment-premium-giveaway/), [`inputStorePaymentPremiumSubscription`](/reference/telegram/types/base/input-store-payment-premium-subscription/), [`inputStorePaymentStarsGift`](/reference/telegram/types/base/input-store-payment-stars-gift/), [`inputStorePaymentStarsGiveaway`](/reference/telegram/types/base/input-store-payment-stars-giveaway/), [`inputStorePaymentStarsTopup`](/reference/telegram/types/base/input-store-payment-stars-topup/)
- Accepted by: [`payments.assignAppStoreTransaction()`](/reference/telegram/functions/payments/assign-app-store-transaction/), [`payments.assignPlayMarketTransaction()`](/reference/telegram/functions/payments/assign-play-market-transaction/), [`payments.canPurchaseStore()`](/reference/telegram/functions/payments/can-purchase-store/), [`payments.launchPrepaidGiveaway()`](/reference/telegram/functions/payments/launch-prepaid-giveaway/), [`inputInvoicePremiumAuthCode`](/reference/telegram/types/base/input-invoice-premium-auth-code/), [`inputInvoicePremiumGiftCode`](/reference/telegram/types/base/input-invoice-premium-gift-code/), [`inputInvoiceStars`](/reference/telegram/types/base/input-invoice-stars/)

[Schema sources](/reference/telegram/#provenance)
