---
title: "inputStorePaymentStarsTopup"
description: "Telegram type inputStorePaymentStarsTopup returning InputStorePaymentPurpose."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputStorePaymentStarsTopup"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf9a2a6cb"
---

## Signature

```tl
inputStorePaymentStarsTopup#f9a2a6cb flags:# stars:long currency:string amount:long spend_purpose_peer:flags.0?InputPeer = InputStorePaymentPurpose;
```

## Result type

`InputStorePaymentPurpose`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| stars | long | — | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |
| spend_purpose_peer | flags.0?InputPeer | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| spend_purpose_peer | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputStorePaymentStarsTopup
```

Public access: `miniproto.raw.types.InputStorePaymentStarsTopup`.

## Result family

[`InputStorePaymentPurpose`](/reference/telegram/types/results/input-store-payment-purpose/)

## Relationships

- Result family: [`InputStorePaymentPurpose`](/reference/telegram/types/results/input-store-payment-purpose/)
- Related constructors: [`inputStorePaymentAuthCode`](/reference/telegram/types/base/input-store-payment-auth-code/), [`inputStorePaymentGiftPremium`](/reference/telegram/types/base/input-store-payment-gift-premium/), [`inputStorePaymentPremiumGiftCode`](/reference/telegram/types/base/input-store-payment-premium-gift-code/), [`inputStorePaymentPremiumGiveaway`](/reference/telegram/types/base/input-store-payment-premium-giveaway/), [`inputStorePaymentPremiumSubscription`](/reference/telegram/types/base/input-store-payment-premium-subscription/), [`inputStorePaymentStarsGift`](/reference/telegram/types/base/input-store-payment-stars-gift/), [`inputStorePaymentStarsGiveaway`](/reference/telegram/types/base/input-store-payment-stars-giveaway/)
- Accepted by: [`payments.assignAppStoreTransaction()`](/reference/telegram/functions/payments/assign-app-store-transaction/), [`payments.assignPlayMarketTransaction()`](/reference/telegram/functions/payments/assign-play-market-transaction/), [`payments.canPurchaseStore()`](/reference/telegram/functions/payments/can-purchase-store/), [`payments.launchPrepaidGiveaway()`](/reference/telegram/functions/payments/launch-prepaid-giveaway/), [`inputInvoicePremiumAuthCode`](/reference/telegram/types/base/input-invoice-premium-auth-code/), [`inputInvoicePremiumGiftCode`](/reference/telegram/types/base/input-invoice-premium-gift-code/), [`inputInvoiceStars`](/reference/telegram/types/base/input-invoice-stars/)

[Schema sources](/reference/telegram/#provenance)
