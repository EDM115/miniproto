# inputStorePaymentStarsTopup

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-stars-topup/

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

[`InputStorePaymentPurpose`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-store-payment-purpose.md)

## Relationships

- Result family: [`InputStorePaymentPurpose`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-store-payment-purpose.md)
- Related constructors: [`inputStorePaymentAuthCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-auth-code.md), [`inputStorePaymentGiftPremium`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-gift-premium.md), [`inputStorePaymentPremiumGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-premium-gift-code.md), [`inputStorePaymentPremiumGiveaway`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-premium-giveaway.md), [`inputStorePaymentPremiumSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-premium-subscription.md), [`inputStorePaymentStarsGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-stars-gift.md), [`inputStorePaymentStarsGiveaway`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-stars-giveaway.md)
- Accepted by: [`payments.assignAppStoreTransaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/assign-app-store-transaction.md), [`payments.assignPlayMarketTransaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/assign-play-market-transaction.md), [`payments.canPurchaseStore()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/can-purchase-store.md), [`payments.launchPrepaidGiveaway()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/launch-prepaid-giveaway.md), [`inputInvoicePremiumAuthCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-auth-code.md), [`inputInvoicePremiumGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-code.md), [`inputInvoiceStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-stars.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
