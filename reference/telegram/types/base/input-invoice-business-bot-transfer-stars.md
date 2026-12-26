# inputInvoiceBusinessBotTransferStars

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-business-bot-transfer-stars/

## Signature

```tl
inputInvoiceBusinessBotTransferStars#f4997e42 bot:InputUser stars:long = InputInvoice;
```

## Result type

`InputInvoice`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bot | InputUser | — | — |  |
| stars | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputInvoiceBusinessBotTransferStars
```

Public access: `miniproto.raw.types.InputInvoiceBusinessBotTransferStars`.

## Result family

[`InputInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-invoice.md)

## Relationships

- Result family: [`InputInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-invoice.md)
- Related constructors: [`inputInvoiceChatInviteSubscription`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-chat-invite-subscription.md), [`inputInvoiceMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-message.md), [`inputInvoicePremiumAuthCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-auth-code.md), [`inputInvoicePremiumGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-code.md), [`inputInvoicePremiumGiftStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-stars.md), [`inputInvoiceSlug`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-slug.md), [`inputInvoiceStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift.md), [`inputInvoiceStarGiftAuctionBid`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-auction-bid.md), [`inputInvoiceStarGiftDropOriginalDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-drop-original-details.md), [`inputInvoiceStarGiftPrepaidUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-prepaid-upgrade.md), [`inputInvoiceStarGiftResale`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-resale.md), [`inputInvoiceStarGiftTransfer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-transfer.md), [`inputInvoiceStarGiftUpgrade`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-upgrade.md), [`inputInvoiceStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-stars.md)
- Accepted by: [`payments.getPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-payment-form.md), [`payments.sendPaymentForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-payment-form.md), [`payments.sendStarsForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/send-stars-form.md), [`payments.validateRequestedInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/validate-requested-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
