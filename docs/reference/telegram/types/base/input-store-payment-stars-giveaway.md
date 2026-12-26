---
title: "inputStorePaymentStarsGiveaway"
description: "Telegram type inputStorePaymentStarsGiveaway returning InputStorePaymentPurpose."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputStorePaymentStarsGiveaway"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x751f08fa"
---

## Signature

```tl
inputStorePaymentStarsGiveaway#751f08fa flags:# only_new_subscribers:flags.0?true winners_are_visible:flags.3?true stars:long boost_peer:InputPeer additional_peers:flags.1?Vector<InputPeer> countries_iso2:flags.2?Vector<string> prize_description:flags.4?string random_id:long until_date:int currency:string amount:long users:int = InputStorePaymentPurpose;
```

## Result type

`InputStorePaymentPurpose`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| only_new_subscribers | flags.0?true | flags.0 | — |  |
| winners_are_visible | flags.3?true | flags.3 | — |  |
| stars | long | — | — |  |
| boost_peer | InputPeer | — | — |  |
| additional_peers | flags.1?Vector<InputPeer> | flags.1 | — |  |
| countries_iso2 | flags.2?Vector<string> | flags.2 | — |  |
| prize_description | flags.4?string | flags.4 | — |  |
| random_id | long | — | — |  |
| until_date | int | — | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |
| users | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| only_new_subscribers | 0 | Controlled by `flags`; present when this bit is set. |
| winners_are_visible | 3 | Controlled by `flags`; present when this bit is set. |
| additional_peers | 1 | Controlled by `flags`; present when this bit is set. |
| countries_iso2 | 2 | Controlled by `flags`; present when this bit is set. |
| prize_description | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputStorePaymentStarsGiveaway
```

Public access: `miniproto.raw.types.InputStorePaymentStarsGiveaway`.

## Result family

[`InputStorePaymentPurpose`](/reference/telegram/types/results/input-store-payment-purpose/)

## Relationships

- Result family: [`InputStorePaymentPurpose`](/reference/telegram/types/results/input-store-payment-purpose/)
- Related constructors: [`inputStorePaymentAuthCode`](/reference/telegram/types/base/input-store-payment-auth-code/), [`inputStorePaymentGiftPremium`](/reference/telegram/types/base/input-store-payment-gift-premium/), [`inputStorePaymentPremiumGiftCode`](/reference/telegram/types/base/input-store-payment-premium-gift-code/), [`inputStorePaymentPremiumGiveaway`](/reference/telegram/types/base/input-store-payment-premium-giveaway/), [`inputStorePaymentPremiumSubscription`](/reference/telegram/types/base/input-store-payment-premium-subscription/), [`inputStorePaymentStarsGift`](/reference/telegram/types/base/input-store-payment-stars-gift/), [`inputStorePaymentStarsTopup`](/reference/telegram/types/base/input-store-payment-stars-topup/)
- Accepted by: [`payments.assignAppStoreTransaction()`](/reference/telegram/functions/payments/assign-app-store-transaction/), [`payments.assignPlayMarketTransaction()`](/reference/telegram/functions/payments/assign-play-market-transaction/), [`payments.canPurchaseStore()`](/reference/telegram/functions/payments/can-purchase-store/), [`payments.launchPrepaidGiveaway()`](/reference/telegram/functions/payments/launch-prepaid-giveaway/), [`inputInvoicePremiumAuthCode`](/reference/telegram/types/base/input-invoice-premium-auth-code/), [`inputInvoicePremiumGiftCode`](/reference/telegram/types/base/input-invoice-premium-gift-code/), [`inputInvoiceStars`](/reference/telegram/types/base/input-invoice-stars/)

[Schema sources](/reference/telegram/#provenance)
