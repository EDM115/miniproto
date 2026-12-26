# inputStorePaymentStarsGiveaway

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-stars-giveaway/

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

[`InputStorePaymentPurpose`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-store-payment-purpose.md)

## Relationships

- Result family: [`InputStorePaymentPurpose`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-store-payment-purpose.md)
- Related constructors: [`inputStorePaymentAuthCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-auth-code.md), [`inputStorePaymentGiftPremium`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-gift-premium.md), [`inputStorePaymentPremiumGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-premium-gift-code.md), [`inputStorePaymentPremiumGiveaway`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-premium-giveaway.md), [`inputStorePaymentPremiumSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-premium-subscription.md), [`inputStorePaymentStarsGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-stars-gift.md), [`inputStorePaymentStarsTopup`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-stars-topup.md)
- Accepted by: [`payments.assignAppStoreTransaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/assign-app-store-transaction.md), [`payments.assignPlayMarketTransaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/assign-play-market-transaction.md), [`payments.canPurchaseStore()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/can-purchase-store.md), [`payments.launchPrepaidGiveaway()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/launch-prepaid-giveaway.md), [`inputInvoicePremiumAuthCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-auth-code.md), [`inputInvoicePremiumGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-code.md), [`inputInvoiceStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-stars.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
