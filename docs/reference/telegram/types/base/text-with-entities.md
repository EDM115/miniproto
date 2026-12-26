---
title: "textWithEntities"
description: "Telegram type textWithEntities returning TextWithEntities."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "textWithEntities"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x751f3146"
---

## Signature

```tl
textWithEntities#751f3146 text:string entities:Vector<MessageEntity> = TextWithEntities;
```

## Result type

`TextWithEntities`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| text | string | — | — |  |
| entities | Vector<MessageEntity> | — | — |  |

## Python binding

```python
from miniproto.raw.types import TextWithEntities
```

Public access: `miniproto.raw.types.TextWithEntities`.

## Result family

[`TextWithEntities`](/reference/telegram/types/results/text-with-entities/)

## Relationships

- Result family: [`TextWithEntities`](/reference/telegram/types/results/text-with-entities/)
- Accepted by: [`bots.setCustomVerification()`](/reference/telegram/functions/bots/set-custom-verification/), [`contacts.addContact()`](/reference/telegram/functions/contacts/add-contact/), [`contacts.updateContactNote()`](/reference/telegram/functions/contacts/update-contact-note/), [`messages.composeMessageWithAI()`](/reference/telegram/functions/messages/compose-message-with-ai/), [`messages.editFactCheck()`](/reference/telegram/functions/messages/edit-fact-check/), [`messages.translateText()`](/reference/telegram/functions/messages/translate-text/), [`payments.buyStarGiftOnchain()`](/reference/telegram/functions/payments/buy-star-gift-onchain/), [`phone.sendGroupCallMessage()`](/reference/telegram/functions/phone/send-group-call-message/), [`aiComposeToneExample`](/reference/telegram/types/base/ai-compose-tone-example/), [`botVerification`](/reference/telegram/types/base/bot-verification/), [`botVerifierSettings`](/reference/telegram/types/base/bot-verifier-settings/), [`chatlists.chatlistInvite`](/reference/telegram/types/chatlists/chatlist-invite/), [`dialogFilter`](/reference/telegram/types/base/dialog-filter/), [`dialogFilterChatlist`](/reference/telegram/types/base/dialog-filter-chatlist/), [`factCheck`](/reference/telegram/types/base/fact-check/), [`groupCallMessage`](/reference/telegram/types/base/group-call-message/), [`inputFeedPostText`](/reference/telegram/types/base/input-feed-post-text/), [`inputInvoicePremiumGiftStars`](/reference/telegram/types/base/input-invoice-premium-gift-stars/), [`inputInvoiceStarGift`](/reference/telegram/types/base/input-invoice-star-gift/), [`inputInvoiceStarGiftAuctionBid`](/reference/telegram/types/base/input-invoice-star-gift-auction-bid/), [`inputInvoiceStarGiftResale`](/reference/telegram/types/base/input-invoice-star-gift-resale/), [`inputPhoneContact`](/reference/telegram/types/base/input-phone-contact/), [`inputPollAnswer`](/reference/telegram/types/base/input-poll-answer/), [`inputStorePaymentPremiumGiftCode`](/reference/telegram/types/base/input-store-payment-premium-gift-code/), [`messageActionGiftCode`](/reference/telegram/types/base/message-action-gift-code/), [`messageActionGiftPremium`](/reference/telegram/types/base/message-action-gift-premium/), [`messageActionStarGift`](/reference/telegram/types/base/message-action-star-gift/), [`messageActionStarGiftUnique`](/reference/telegram/types/base/message-action-star-gift-unique/), [`messages.composedMessageWithAI`](/reference/telegram/types/messages/composed-message-with-ai/), [`messages.translateResult`](/reference/telegram/types/messages/translate-result/), [`payments.checkCanSendGiftResultFail`](/reference/telegram/types/payments/check-can-send-gift-result-fail/), [`pendingSuggestion`](/reference/telegram/types/base/pending-suggestion/), [`poll`](/reference/telegram/types/base/poll/), [`pollAnswer`](/reference/telegram/types/base/poll-answer/), [`savedStarGift`](/reference/telegram/types/base/saved-star-gift/), [`sendMessageTextDraftAction`](/reference/telegram/types/base/send-message-text-draft-action/), [`starGiftAttributeOriginalDetails`](/reference/telegram/types/base/star-gift-attribute-original-details/), [`starGiftAuctionAcquiredGift`](/reference/telegram/types/base/star-gift-auction-acquired-gift/), [`todoItem`](/reference/telegram/types/base/todo-item/), [`todoList`](/reference/telegram/types/base/todo-list/), [`userFull`](/reference/telegram/types/base/user-full/)
- Returned by: [`messages.summarizeText()`](/reference/telegram/functions/messages/summarize-text/)

[Schema sources](/reference/telegram/#provenance)
