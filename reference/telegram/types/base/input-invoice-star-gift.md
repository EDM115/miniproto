# inputInvoiceStarGift

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift/

## Signature

```tl
inputInvoiceStarGift#e8625e92 flags:# hide_name:flags.0?true include_upgrade:flags.2?true peer:InputPeer gift_id:long message:flags.1?TextWithEntities = InputInvoice;
```

## Result type

`InputInvoice`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| hide_name | flags.0?true | flags.0 | — |  |
| include_upgrade | flags.2?true | flags.2 | — |  |
| peer | InputPeer | — | — |  |
| gift_id | long | — | — |  |
| message | flags.1?TextWithEntities | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| hide_name | 0 | Controlled by `flags`; present when this bit is set. |
| include_upgrade | 2 | Controlled by `flags`; present when this bit is set. |
| message | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputInvoiceStarGift
```

Public access: `miniproto.raw.types.InputInvoiceStarGift`.

## Result family

[`InputInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-invoice.md)

## Relationships

- Result family: [`InputInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-invoice.md)
- Related constructors: [`inputInvoiceBusinessBotTransferStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-business-bot-transfer-stars.md), [`inputInvoiceChatInviteSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-chat-invite-subscription.md), [`inputInvoiceMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-message.md), [`inputInvoicePremiumAuthCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-auth-code.md), [`inputInvoicePremiumGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-code.md), [`inputInvoicePremiumGiftStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-stars.md), [`inputInvoiceSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-slug.md), [`inputInvoiceStarGiftAuctionBid`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-auction-bid.md), [`inputInvoiceStarGiftDropOriginalDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-drop-original-details.md), [`inputInvoiceStarGiftPrepaidUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-prepaid-upgrade.md), [`inputInvoiceStarGiftResale`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-resale.md), [`inputInvoiceStarGiftTransfer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-transfer.md), [`inputInvoiceStarGiftUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-upgrade.md), [`inputInvoiceStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-stars.md)
- Accepted by: [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`payments.sendPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-payment-form.md), [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md), [`payments.validateRequestedInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/validate-requested-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
