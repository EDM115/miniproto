---
title: "inputInvoiceStarGiftResale"
description: "Telegram type inputInvoiceStarGiftResale returning InputInvoice."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputInvoiceStarGiftResale"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe9b0c658"
---

## Signature

```tl
inputInvoiceStarGiftResale#e9b0c658 flags:# ton:flags.0?true show_name:flags.2?true slug:string to_id:InputPeer message:flags.1?TextWithEntities = InputInvoice;
```

## Result type

`InputInvoice`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| ton | flags.0?true | flags.0 | — |  |
| show_name | flags.2?true | flags.2 | — |  |
| slug | string | — | — |  |
| to_id | InputPeer | — | — |  |
| message | flags.1?TextWithEntities | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| ton | 0 | Controlled by `flags`; present when this bit is set. |
| show_name | 2 | Controlled by `flags`; present when this bit is set. |
| message | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputInvoiceStarGiftResale
```

Public access: `miniproto.raw.types.InputInvoiceStarGiftResale`.

## Result family

[`InputInvoice`](/reference/telegram/types/results/input-invoice/)

## Relationships

- Result family: [`InputInvoice`](/reference/telegram/types/results/input-invoice/)
- Related constructors: [`inputInvoiceBusinessBotTransferStars`](/reference/telegram/types/base/input-invoice-business-bot-transfer-stars/), [`inputInvoiceChatInviteSubscription`](/reference/telegram/types/base/input-invoice-chat-invite-subscription/), [`inputInvoiceMessage`](/reference/telegram/types/base/input-invoice-message/), [`inputInvoicePremiumAuthCode`](/reference/telegram/types/base/input-invoice-premium-auth-code/), [`inputInvoicePremiumGiftCode`](/reference/telegram/types/base/input-invoice-premium-gift-code/), [`inputInvoicePremiumGiftStars`](/reference/telegram/types/base/input-invoice-premium-gift-stars/), [`inputInvoiceSlug`](/reference/telegram/types/base/input-invoice-slug/), [`inputInvoiceStarGift`](/reference/telegram/types/base/input-invoice-star-gift/), [`inputInvoiceStarGiftAuctionBid`](/reference/telegram/types/base/input-invoice-star-gift-auction-bid/), [`inputInvoiceStarGiftDropOriginalDetails`](/reference/telegram/types/base/input-invoice-star-gift-drop-original-details/), [`inputInvoiceStarGiftPrepaidUpgrade`](/reference/telegram/types/base/input-invoice-star-gift-prepaid-upgrade/), [`inputInvoiceStarGiftTransfer`](/reference/telegram/types/base/input-invoice-star-gift-transfer/), [`inputInvoiceStarGiftUpgrade`](/reference/telegram/types/base/input-invoice-star-gift-upgrade/), [`inputInvoiceStars`](/reference/telegram/types/base/input-invoice-stars/)
- Accepted by: [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/), [`payments.sendPaymentForm()`](/reference/telegram/functions/payments/send-payment-form/), [`payments.sendStarsForm()`](/reference/telegram/functions/payments/send-stars-form/), [`payments.validateRequestedInfo()`](/reference/telegram/functions/payments/validate-requested-info/)

[Schema sources](/reference/telegram/#provenance)
