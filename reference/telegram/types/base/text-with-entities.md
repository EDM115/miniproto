# textWithEntities

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/text-with-entities/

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

[`TextWithEntities`](https://edm115.github.io/miniproto/reference/telegram/types/results/text-with-entities.md)

## Relationships

- Result family: [`TextWithEntities`](https://edm115.github.io/miniproto/reference/telegram/types/results/text-with-entities.md)
- Accepted by: [`bots.setCustomVerification()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-custom-verification.md), [`contacts.addContact()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/add-contact.md), [`contacts.updateContactNote()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/update-contact-note.md), [`messages.composeMessageWithAI()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/compose-message-with-ai.md), [`messages.editFactCheck()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-fact-check.md), [`messages.translateText()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/translate-text.md), [`payments.buyStarGiftOnchain()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/buy-star-gift-onchain.md), [`phone.sendGroupCallMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-group-call-message.md), [`aiComposeToneExample`](https://edm115.github.io/miniproto/reference/telegram/types/base/ai-compose-tone-example.md), [`botVerification`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-verification.md), [`botVerifierSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-verifier-settings.md), [`chatlists.chatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite.md), [`dialogFilter`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-filter.md), [`dialogFilterChatlist`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-filter-chatlist.md), [`factCheck`](https://edm115.github.io/miniproto/reference/telegram/types/base/fact-check.md), [`groupCallMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/group-call-message.md), [`inputFeedPostText`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-feed-post-text.md), [`inputInvoicePremiumGiftStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-premium-gift-stars.md), [`inputInvoiceStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift.md), [`inputInvoiceStarGiftAuctionBid`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-auction-bid.md), [`inputInvoiceStarGiftResale`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-invoice-star-gift-resale.md), [`inputPhoneContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-phone-contact.md), [`inputPollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-poll-answer.md), [`inputStorePaymentPremiumGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-store-payment-premium-gift-code.md), [`messageActionGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-gift-code.md), [`messageActionGiftPremium`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-gift-premium.md), [`messageActionStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift.md), [`messageActionStarGiftUnique`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift-unique.md), [`messages.composedMessageWithAI`](https://edm115.github.io/miniproto/reference/telegram/types/messages/composed-message-with-ai.md), [`messages.translateResult`](https://edm115.github.io/miniproto/reference/telegram/types/messages/translate-result.md), [`payments.checkCanSendGiftResultFail`](https://edm115.github.io/miniproto/reference/telegram/types/payments/check-can-send-gift-result-fail.md), [`pendingSuggestion`](https://edm115.github.io/miniproto/reference/telegram/types/base/pending-suggestion.md), [`poll`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll.md), [`pollAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/poll-answer.md), [`savedStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/saved-star-gift.md), [`sendMessageTextDraftAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/send-message-text-draft-action.md), [`starGiftAttributeOriginalDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-attribute-original-details.md), [`starGiftAuctionAcquiredGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/star-gift-auction-acquired-gift.md), [`todoItem`](https://edm115.github.io/miniproto/reference/telegram/types/base/todo-item.md), [`todoList`](https://edm115.github.io/miniproto/reference/telegram/types/base/todo-list.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)
- Returned by: [`messages.summarizeText()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/summarize-text.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
