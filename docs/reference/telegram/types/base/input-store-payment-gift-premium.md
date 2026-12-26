---
title: "inputStorePaymentGiftPremium"
description: "Telegram type inputStorePaymentGiftPremium returning InputStorePaymentPurpose."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputStorePaymentGiftPremium"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x616f7fe8"
---

## Signature

```tl
inputStorePaymentGiftPremium#616f7fe8 user_id:InputUser currency:string amount:long = InputStorePaymentPurpose;
```

## Result type

`InputStorePaymentPurpose`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| user_id | InputUser | — | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputStorePaymentGiftPremium
```

Public access: `miniproto.raw.types.InputStorePaymentGiftPremium`.

## Result family

[`InputStorePaymentPurpose`](/reference/telegram/types/results/input-store-payment-purpose/)

## Relationships

- Result family: [`InputStorePaymentPurpose`](/reference/telegram/types/results/input-store-payment-purpose/)
- Related constructors: [`inputStorePaymentAuthCode`](/reference/telegram/types/base/input-store-payment-auth-code/), [`inputStorePaymentPremiumGiftCode`](/reference/telegram/types/base/input-store-payment-premium-gift-code/), [`inputStorePaymentPremiumGiveaway`](/reference/telegram/types/base/input-store-payment-premium-giveaway/), [`inputStorePaymentPremiumSubscription`](/reference/telegram/types/base/input-store-payment-premium-subscription/), [`inputStorePaymentStarsGift`](/reference/telegram/types/base/input-store-payment-stars-gift/), [`inputStorePaymentStarsGiveaway`](/reference/telegram/types/base/input-store-payment-stars-giveaway/), [`inputStorePaymentStarsTopup`](/reference/telegram/types/base/input-store-payment-stars-topup/)
- Accepted by: [`payments.assignAppStoreTransaction()`](/reference/telegram/functions/payments/assign-app-store-transaction/), [`payments.assignPlayMarketTransaction()`](/reference/telegram/functions/payments/assign-play-market-transaction/), [`payments.canPurchaseStore()`](/reference/telegram/functions/payments/can-purchase-store/), [`payments.launchPrepaidGiveaway()`](/reference/telegram/functions/payments/launch-prepaid-giveaway/), [`inputInvoicePremiumAuthCode`](/reference/telegram/types/base/input-invoice-premium-auth-code/), [`inputInvoicePremiumGiftCode`](/reference/telegram/types/base/input-invoice-premium-gift-code/), [`inputInvoiceStars`](/reference/telegram/types/base/input-invoice-stars/)

[Schema sources](/reference/telegram/#provenance)
