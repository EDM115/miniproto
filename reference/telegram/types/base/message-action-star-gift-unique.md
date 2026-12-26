# messageActionStarGiftUnique

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift-unique/

## Signature

```tl
messageActionStarGiftUnique#7e1c1187 flags:# upgrade:flags.0?true transferred:flags.1?true saved:flags.2?true refunded:flags.5?true prepaid_upgrade:flags.11?true assigned:flags.13?true from_offer:flags.14?true craft:flags.16?true name_hidden:flags.17?true gift:StarGift can_export_at:flags.3?int transfer_stars:flags.4?long from_id:flags.6?Peer peer:flags.7?Peer saved_id:flags.7?long resale_amount:flags.8?StarsAmount can_transfer_at:flags.9?int can_resell_at:flags.10?int drop_original_details_stars:flags.12?long can_craft_at:flags.15?int message:flags.18?TextWithEntities = MessageAction;
```

## Result type

`MessageAction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| upgrade | flags.0?true | flags.0 | — |  |
| transferred | flags.1?true | flags.1 | — |  |
| saved | flags.2?true | flags.2 | — |  |
| refunded | flags.5?true | flags.5 | — |  |
| prepaid_upgrade | flags.11?true | flags.11 | — |  |
| assigned | flags.13?true | flags.13 | — |  |
| from_offer | flags.14?true | flags.14 | — |  |
| craft | flags.16?true | flags.16 | — |  |
| name_hidden | flags.17?true | flags.17 | — |  |
| gift | StarGift | — | — |  |
| can_export_at | flags.3?int | flags.3 | — |  |
| transfer_stars | flags.4?long | flags.4 | — |  |
| from_id | flags.6?Peer | flags.6 | — |  |
| peer | flags.7?Peer | flags.7 | — |  |
| saved_id | flags.7?long | flags.7 | — |  |
| resale_amount | flags.8?StarsAmount | flags.8 | — |  |
| can_transfer_at | flags.9?int | flags.9 | — |  |
| can_resell_at | flags.10?int | flags.10 | — |  |
| drop_original_details_stars | flags.12?long | flags.12 | — |  |
| can_craft_at | flags.15?int | flags.15 | — |  |
| message | flags.18?TextWithEntities | flags.18 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| upgrade | 0 | Controlled by `flags`; present when this bit is set. |
| transferred | 1 | Controlled by `flags`; present when this bit is set. |
| saved | 2 | Controlled by `flags`; present when this bit is set. |
| refunded | 5 | Controlled by `flags`; present when this bit is set. |
| prepaid_upgrade | 11 | Controlled by `flags`; present when this bit is set. |
| assigned | 13 | Controlled by `flags`; present when this bit is set. |
| from_offer | 14 | Controlled by `flags`; present when this bit is set. |
| craft | 16 | Controlled by `flags`; present when this bit is set. |
| name_hidden | 17 | Controlled by `flags`; present when this bit is set. |
| can_export_at | 3 | Controlled by `flags`; present when this bit is set. |
| transfer_stars | 4 | Controlled by `flags`; present when this bit is set. |
| from_id | 6 | Controlled by `flags`; present when this bit is set. |
| peer | 7 | Controlled by `flags`; present when this bit is set. |
| saved_id | 7 | Controlled by `flags`; present when this bit is set. |
| resale_amount | 8 | Controlled by `flags`; present when this bit is set. |
| can_transfer_at | 9 | Controlled by `flags`; present when this bit is set. |
| can_resell_at | 10 | Controlled by `flags`; present when this bit is set. |
| drop_original_details_stars | 12 | Controlled by `flags`; present when this bit is set. |
| can_craft_at | 15 | Controlled by `flags`; present when this bit is set. |
| message | 18 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageActionStarGiftUnique
```

Public access: `miniproto.raw.types.MessageActionStarGiftUnique`.

## Result family

[`MessageAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-action.md)

## Relationships

- Result family: [`MessageAction`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-action.md)
- Related constructors: [`messageActionBoostApply`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-boost-apply.md), [`messageActionBotAllowed`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-bot-allowed.md), [`messageActionBotInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-bot-invite.md), [`messageActionChangeCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-change-community.md), [`messageActionChangeCreator`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-change-creator.md), [`messageActionChannelCreate`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-channel-create.md), [`messageActionChannelMigrateFrom`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-channel-migrate-from.md), [`messageActionChatAddUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-add-user.md), [`messageActionChatCreate`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-create.md), [`messageActionChatDeletePhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-delete-photo.md), [`messageActionChatDeleteUser`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-delete-user.md), [`messageActionChatEditPhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-edit-photo.md), [`messageActionChatEditTitle`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-edit-title.md), [`messageActionChatJoinedByLink`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-joined-by-link.md), [`messageActionChatJoinedByRequest`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-joined-by-request.md), [`messageActionChatJoinedViaCommunity`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-joined-via-community.md), [`messageActionChatMigrateTo`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-chat-migrate-to.md), [`messageActionConferenceCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-conference-call.md), [`messageActionContactSignUp`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-contact-sign-up.md), [`messageActionCustomAction`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-custom-action.md), [`messageActionEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-empty.md), [`messageActionGameScore`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-game-score.md), [`messageActionGeoProximityReached`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-geo-proximity-reached.md), [`messageActionGiftCode`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-gift-code.md), [`messageActionGiftPremium`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-gift-premium.md), [`messageActionGiftStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-gift-stars.md), [`messageActionGiftTon`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-gift-ton.md), [`messageActionGiveawayLaunch`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-giveaway-launch.md), [`messageActionGiveawayResults`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-giveaway-results.md), [`messageActionGramTransfer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-gram-transfer.md), [`messageActionGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-group-call.md), [`messageActionGroupCallScheduled`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-group-call-scheduled.md), [`messageActionHistoryClear`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-history-clear.md), [`messageActionInviteToGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-invite-to-group-call.md), [`messageActionManagedBotCreated`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-managed-bot-created.md), [`messageActionNewCreatorPending`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-new-creator-pending.md), [`messageActionNoForwardsRequest`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-no-forwards-request.md), [`messageActionNoForwardsToggle`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-no-forwards-toggle.md), [`messageActionNoPaidMessagesTokenUsed`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-no-paid-messages-token-used.md), [`messageActionPaidMessagesPrice`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-paid-messages-price.md), [`messageActionPaidMessagesRefunded`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-paid-messages-refunded.md), [`messageActionPaymentRefunded`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-payment-refunded.md), [`messageActionPaymentSent`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-payment-sent.md), [`messageActionPaymentSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-payment-sent-me.md), [`messageActionPhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-phone-call.md), [`messageActionPinMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-pin-message.md), [`messageActionPollAppendAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-poll-append-answer.md), [`messageActionPollDeleteAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-poll-delete-answer.md), [`messageActionPrizeStars`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-prize-stars.md), [`messageActionRequestedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-requested-peer.md), [`messageActionRequestedPeerSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-requested-peer-sent-me.md), [`messageActionScreenshotTaken`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-screenshot-taken.md), [`messageActionSecureValuesSent`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-secure-values-sent.md), [`messageActionSecureValuesSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-secure-values-sent-me.md), [`messageActionSetChatTheme`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-set-chat-theme.md), [`messageActionSetChatWallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-set-chat-wall-paper.md), [`messageActionSetMessagesTTL`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-set-messages-ttl.md), [`messageActionStarGift`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift.md), [`messageActionStarGiftOnchainOffer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift-onchain-offer.md), [`messageActionStarGiftPurchaseOffer`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift-purchase-offer.md), [`messageActionStarGiftPurchaseOfferDeclined`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-star-gift-purchase-offer-declined.md), [`messageActionSuggestBirthday`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggest-birthday.md), [`messageActionSuggestProfilePhoto`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggest-profile-photo.md), [`messageActionSuggestedPostApproval`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggested-post-approval.md), [`messageActionSuggestedPostRefund`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggested-post-refund.md), [`messageActionSuggestedPostSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-suggested-post-success.md), [`messageActionTodoAppendTasks`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-todo-append-tasks.md), [`messageActionTodoCompletions`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-todo-completions.md), [`messageActionTopicCreate`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-topic-create.md), [`messageActionTopicEdit`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-topic-edit.md), [`messageActionWalletTonConnectRequest`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-wallet-ton-connect-request.md), [`messageActionWebViewDataSent`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-web-view-data-sent.md), [`messageActionWebViewDataSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-web-view-data-sent-me.md)
- Accepted by: [`messageService`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-service.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
