# messageActionStarGiftOnchainOffer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift-onchain-offer/

## Signature

```tl
messageActionStarGiftOnchainOffer#444a6568 flags:# accepted:flags.0?true declined:flags.1?true cancelled:flags.2?true expired:flags.3?true settled:flags.6?true buyer:flags.7?true cancelling:flags.8?true offer_id:long gift:StarGift amount:long fee_bps:int expires_at:int offer_address:string buyer_refund:flags.4?long fine:flags.5?long = MessageAction;
```

## Result type

`MessageAction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| accepted | flags.0?true | flags.0 | — |  |
| declined | flags.1?true | flags.1 | — |  |
| cancelled | flags.2?true | flags.2 | — |  |
| expired | flags.3?true | flags.3 | — |  |
| settled | flags.6?true | flags.6 | — |  |
| buyer | flags.7?true | flags.7 | — |  |
| cancelling | flags.8?true | flags.8 | — |  |
| offer_id | long | — | — |  |
| gift | StarGift | — | — |  |
| amount | long | — | — |  |
| fee_bps | int | — | — |  |
| expires_at | int | — | — |  |
| offer_address | string | — | — |  |
| buyer_refund | flags.4?long | flags.4 | — |  |
| fine | flags.5?long | flags.5 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| accepted | 0 | Controlled by `flags`; present when this bit is set. |
| declined | 1 | Controlled by `flags`; present when this bit is set. |
| cancelled | 2 | Controlled by `flags`; present when this bit is set. |
| expired | 3 | Controlled by `flags`; present when this bit is set. |
| settled | 6 | Controlled by `flags`; present when this bit is set. |
| buyer | 7 | Controlled by `flags`; present when this bit is set. |
| cancelling | 8 | Controlled by `flags`; present when this bit is set. |
| buyer_refund | 4 | Controlled by `flags`; present when this bit is set. |
| fine | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageActionStarGiftOnchainOffer
```

Public access: `miniproto.raw.types.MessageActionStarGiftOnchainOffer`.

## Result family

[`MessageAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-action.md)

## Relationships

- Result family: [`MessageAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-action.md)
- Related constructors: [`messageActionBoostApply`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-boost-apply.md), [`messageActionBotAllowed`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-bot-allowed.md), [`messageActionBotInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-bot-invite.md), [`messageActionChangeCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-change-community.md), [`messageActionChangeCreator`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-change-creator.md), [`messageActionChannelCreate`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-channel-create.md), [`messageActionChannelMigrateFrom`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-channel-migrate-from.md), [`messageActionChatAddUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-add-user.md), [`messageActionChatCreate`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-create.md), [`messageActionChatDeletePhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-delete-photo.md), [`messageActionChatDeleteUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-delete-user.md), [`messageActionChatEditPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-edit-photo.md), [`messageActionChatEditTitle`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-edit-title.md), [`messageActionChatJoinedByLink`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-joined-by-link.md), [`messageActionChatJoinedByRequest`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-joined-by-request.md), [`messageActionChatJoinedViaCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-joined-via-community.md), [`messageActionChatMigrateTo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-migrate-to.md), [`messageActionConferenceCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-conference-call.md), [`messageActionContactSignUp`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-contact-sign-up.md), [`messageActionCustomAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-custom-action.md), [`messageActionEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-empty.md), [`messageActionGameScore`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-game-score.md), [`messageActionGeoProximityReached`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-geo-proximity-reached.md), [`messageActionGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-gift-code.md), [`messageActionGiftPremium`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-gift-premium.md), [`messageActionGiftStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-gift-stars.md), [`messageActionGiftTon`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-gift-ton.md), [`messageActionGiveawayLaunch`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-giveaway-launch.md), [`messageActionGiveawayResults`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-giveaway-results.md), [`messageActionGramTransfer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-gram-transfer.md), [`messageActionGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-group-call.md), [`messageActionGroupCallScheduled`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-group-call-scheduled.md), [`messageActionHistoryClear`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-history-clear.md), [`messageActionInviteToGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-invite-to-group-call.md), [`messageActionManagedBotCreated`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-managed-bot-created.md), [`messageActionNewCreatorPending`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-new-creator-pending.md), [`messageActionNoForwardsRequest`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-no-forwards-request.md), [`messageActionNoForwardsToggle`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-no-forwards-toggle.md), [`messageActionNoPaidMessagesTokenUsed`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-no-paid-messages-token-used.md), [`messageActionPaidMessagesPrice`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-paid-messages-price.md), [`messageActionPaidMessagesRefunded`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-paid-messages-refunded.md), [`messageActionPaymentRefunded`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-payment-refunded.md), [`messageActionPaymentSent`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-payment-sent.md), [`messageActionPaymentSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-payment-sent-me.md), [`messageActionPhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-phone-call.md), [`messageActionPinMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-pin-message.md), [`messageActionPollAppendAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-poll-append-answer.md), [`messageActionPollDeleteAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-poll-delete-answer.md), [`messageActionPrizeStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-prize-stars.md), [`messageActionRequestedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-requested-peer.md), [`messageActionRequestedPeerSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-requested-peer-sent-me.md), [`messageActionScreenshotTaken`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-screenshot-taken.md), [`messageActionSecureValuesSent`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-secure-values-sent.md), [`messageActionSecureValuesSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-secure-values-sent-me.md), [`messageActionSetChatTheme`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-set-chat-theme.md), [`messageActionSetChatWallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-set-chat-wall-paper.md), [`messageActionSetMessagesTTL`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-set-messages-ttl.md), [`messageActionStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift.md), [`messageActionStarGiftPurchaseOffer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift-purchase-offer.md), [`messageActionStarGiftPurchaseOfferDeclined`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift-purchase-offer-declined.md), [`messageActionStarGiftUnique`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift-unique.md), [`messageActionSuggestBirthday`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggest-birthday.md), [`messageActionSuggestProfilePhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggest-profile-photo.md), [`messageActionSuggestedPostApproval`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggested-post-approval.md), [`messageActionSuggestedPostRefund`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggested-post-refund.md), [`messageActionSuggestedPostSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggested-post-success.md), [`messageActionTodoAppendTasks`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-todo-append-tasks.md), [`messageActionTodoCompletions`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-todo-completions.md), [`messageActionTopicCreate`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-topic-create.md), [`messageActionTopicEdit`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-topic-edit.md), [`messageActionWalletTonConnectRequest`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-wallet-ton-connect-request.md), [`messageActionWebViewDataSent`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-web-view-data-sent.md), [`messageActionWebViewDataSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-web-view-data-sent-me.md)
- Accepted by: [`messageService`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-service.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
