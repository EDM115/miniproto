# message

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message/

## Signature

```tl
message#7600b9d3 flags:# out:flags.1?true mentioned:flags.4?true media_unread:flags.5?true silent:flags.13?true post:flags.14?true from_scheduled:flags.18?true legacy:flags.19?true edit_hide:flags.21?true pinned:flags.24?true noforwards:flags.26?true invert_media:flags.27?true flags2:# offline:flags2.1?true video_processing_pending:flags2.4?true paid_suggested_post_stars:flags2.8?true paid_suggested_post_ton:flags2.9?true id:int from_id:flags.8?Peer from_boosts_applied:flags.29?int from_rank:flags2.12?string peer_id:Peer saved_peer_id:flags.28?Peer fwd_from:flags.2?MessageFwdHeader via_bot_id:flags.11?long via_business_bot_id:flags2.0?long guestchat_via_from:flags2.19?Peer reply_to:flags.3?MessageReplyHeader date:int message:string media:flags.9?MessageMedia reply_markup:flags.6?ReplyMarkup entities:flags.7?Vector<MessageEntity> views:flags.10?int forwards:flags.10?int replies:flags.23?MessageReplies edit_date:flags.15?int post_author:flags.16?string grouped_id:flags.17?long reactions:flags.20?MessageReactions restriction_reason:flags.22?Vector<RestrictionReason> ttl_period:flags.25?int quick_reply_shortcut_id:flags.30?int effect:flags2.2?long factcheck:flags2.3?FactCheck report_delivery_until_date:flags2.5?int paid_message_stars:flags2.6?long suggested_post:flags2.7?SuggestedPost schedule_repeat_period:flags2.10?int summary_from_language:flags2.11?string rich_message:flags2.13?RichMessage = Message;
```

## Result type

`Message`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| out | flags.1?true | flags.1 | — |  |
| mentioned | flags.4?true | flags.4 | — |  |
| media_unread | flags.5?true | flags.5 | — |  |
| silent | flags.13?true | flags.13 | — |  |
| post | flags.14?true | flags.14 | — |  |
| from_scheduled | flags.18?true | flags.18 | — |  |
| legacy | flags.19?true | flags.19 | — |  |
| edit_hide | flags.21?true | flags.21 | — |  |
| pinned | flags.24?true | flags.24 | — |  |
| noforwards | flags.26?true | flags.26 | — |  |
| invert_media | flags.27?true | flags.27 | — |  |
| flags2 | # | flag word | — |  |
| offline | flags2.1?true | flags2.1 | — |  |
| video_processing_pending | flags2.4?true | flags2.4 | — |  |
| paid_suggested_post_stars | flags2.8?true | flags2.8 | — |  |
| paid_suggested_post_ton | flags2.9?true | flags2.9 | — |  |
| id | int | — | — |  |
| from_id | flags.8?Peer | flags.8 | — |  |
| from_boosts_applied | flags.29?int | flags.29 | — |  |
| from_rank | flags2.12?string | flags2.12 | — |  |
| peer_id | Peer | — | — |  |
| saved_peer_id | flags.28?Peer | flags.28 | — |  |
| fwd_from | flags.2?MessageFwdHeader | flags.2 | — |  |
| via_bot_id | flags.11?long | flags.11 | — |  |
| via_business_bot_id | flags2.0?long | flags2.0 | — |  |
| guestchat_via_from | flags2.19?Peer | flags2.19 | — |  |
| reply_to | flags.3?MessageReplyHeader | flags.3 | — |  |
| date | int | — | — |  |
| message | string | — | — |  |
| media | flags.9?MessageMedia | flags.9 | — |  |
| reply_markup | flags.6?ReplyMarkup | flags.6 | — |  |
| entities | flags.7?Vector<MessageEntity> | flags.7 | — |  |
| views | flags.10?int | flags.10 | — |  |
| forwards | flags.10?int | flags.10 | — |  |
| replies | flags.23?MessageReplies | flags.23 | — |  |
| edit_date | flags.15?int | flags.15 | — |  |
| post_author | flags.16?string | flags.16 | — |  |
| grouped_id | flags.17?long | flags.17 | — |  |
| reactions | flags.20?MessageReactions | flags.20 | — |  |
| restriction_reason | flags.22?Vector<RestrictionReason> | flags.22 | — |  |
| ttl_period | flags.25?int | flags.25 | — |  |
| quick_reply_shortcut_id | flags.30?int | flags.30 | — |  |
| effect | flags2.2?long | flags2.2 | — |  |
| factcheck | flags2.3?FactCheck | flags2.3 | — |  |
| report_delivery_until_date | flags2.5?int | flags2.5 | — |  |
| paid_message_stars | flags2.6?long | flags2.6 | — |  |
| suggested_post | flags2.7?SuggestedPost | flags2.7 | — |  |
| schedule_repeat_period | flags2.10?int | flags2.10 | — |  |
| summary_from_language | flags2.11?string | flags2.11 | — |  |
| rich_message | flags2.13?RichMessage | flags2.13 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| out | 1 | Controlled by `flags`; present when this bit is set. |
| mentioned | 4 | Controlled by `flags`; present when this bit is set. |
| media_unread | 5 | Controlled by `flags`; present when this bit is set. |
| silent | 13 | Controlled by `flags`; present when this bit is set. |
| post | 14 | Controlled by `flags`; present when this bit is set. |
| from_scheduled | 18 | Controlled by `flags`; present when this bit is set. |
| legacy | 19 | Controlled by `flags`; present when this bit is set. |
| edit_hide | 21 | Controlled by `flags`; present when this bit is set. |
| pinned | 24 | Controlled by `flags`; present when this bit is set. |
| noforwards | 26 | Controlled by `flags`; present when this bit is set. |
| invert_media | 27 | Controlled by `flags`; present when this bit is set. |
| offline | 1 | Controlled by `flags2`; present when this bit is set. |
| video_processing_pending | 4 | Controlled by `flags2`; present when this bit is set. |
| paid_suggested_post_stars | 8 | Controlled by `flags2`; present when this bit is set. |
| paid_suggested_post_ton | 9 | Controlled by `flags2`; present when this bit is set. |
| from_id | 8 | Controlled by `flags`; present when this bit is set. |
| from_boosts_applied | 29 | Controlled by `flags`; present when this bit is set. |
| from_rank | 12 | Controlled by `flags2`; present when this bit is set. |
| saved_peer_id | 28 | Controlled by `flags`; present when this bit is set. |
| fwd_from | 2 | Controlled by `flags`; present when this bit is set. |
| via_bot_id | 11 | Controlled by `flags`; present when this bit is set. |
| via_business_bot_id | 0 | Controlled by `flags2`; present when this bit is set. |
| guestchat_via_from | 19 | Controlled by `flags2`; present when this bit is set. |
| reply_to | 3 | Controlled by `flags`; present when this bit is set. |
| media | 9 | Controlled by `flags`; present when this bit is set. |
| reply_markup | 6 | Controlled by `flags`; present when this bit is set. |
| entities | 7 | Controlled by `flags`; present when this bit is set. |
| views | 10 | Controlled by `flags`; present when this bit is set. |
| forwards | 10 | Controlled by `flags`; present when this bit is set. |
| replies | 23 | Controlled by `flags`; present when this bit is set. |
| edit_date | 15 | Controlled by `flags`; present when this bit is set. |
| post_author | 16 | Controlled by `flags`; present when this bit is set. |
| grouped_id | 17 | Controlled by `flags`; present when this bit is set. |
| reactions | 20 | Controlled by `flags`; present when this bit is set. |
| restriction_reason | 22 | Controlled by `flags`; present when this bit is set. |
| ttl_period | 25 | Controlled by `flags`; present when this bit is set. |
| quick_reply_shortcut_id | 30 | Controlled by `flags`; present when this bit is set. |
| effect | 2 | Controlled by `flags2`; present when this bit is set. |
| factcheck | 3 | Controlled by `flags2`; present when this bit is set. |
| report_delivery_until_date | 5 | Controlled by `flags2`; present when this bit is set. |
| paid_message_stars | 6 | Controlled by `flags2`; present when this bit is set. |
| suggested_post | 7 | Controlled by `flags2`; present when this bit is set. |
| schedule_repeat_period | 10 | Controlled by `flags2`; present when this bit is set. |
| summary_from_language | 11 | Controlled by `flags2`; present when this bit is set. |
| rich_message | 13 | Controlled by `flags2`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Message
```

Public access: `miniproto.raw.types.Message`.

## Result family

[`Message`](https://edm115.github.io/miniproto/reference/telegram/types/results/message.md)

## Relationships

- Result family: [`Message`](https://edm115.github.io/miniproto/reference/telegram/types/results/message.md)
- Related constructors: [`messageEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-empty.md), [`messageService`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-service.md)
- Accepted by: [`channelAdminLogEventActionDeleteMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-delete-message.md), [`channelAdminLogEventActionEditMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-edit-message.md), [`channelAdminLogEventActionSendMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-send-message.md), [`channelAdminLogEventActionStopPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-stop-poll.md), [`channelAdminLogEventActionUpdatePinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-update-pinned.md), [`feed.feedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/feed/feed-messages.md), [`feedItemMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/feed-item-message.md), [`feedItemMessageGroup`](https://edm115.github.io/miniproto/reference/telegram/types/base/feed-item-message-group.md), [`messages.channelMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/channel-messages.md), [`messages.dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs.md), [`messages.dialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-slice.md), [`messages.discussionMessage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/discussion-message.md), [`messages.forumTopics`](https://edm115.github.io/miniproto/reference/telegram/types/messages/forum-topics.md), [`messages.messages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages.md), [`messages.messagesSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-slice.md), [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md), [`messages.quickReplies`](https://edm115.github.io/miniproto/reference/telegram/types/messages/quick-replies.md), [`messages.savedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs.md), [`messages.savedDialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-slice.md), [`messages.searchResultsCalendar`](https://edm115.github.io/miniproto/reference/telegram/types/messages/search-results-calendar.md), [`publicForwardMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/public-forward-message.md), [`storyReactionPublicForward`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-reaction-public-forward.md), [`storyViewPublicForward`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-view-public-forward.md), [`updateBotEditBusinessMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-edit-business-message.md), [`updateBotGuestChatQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-guest-chat-query.md), [`updateBotNewBusinessMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-new-business-message.md), [`updateBusinessBotCallbackQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-business-bot-callback-query.md), [`updateChannelTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-channel-too-long.md), [`updateEditChannelMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-edit-channel-message.md), [`updateEditMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-edit-message.md), [`updateNewChannelMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-new-channel-message.md), [`updateNewMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-new-message.md), [`updateNewScheduledMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-new-scheduled-message.md), [`updateQuickReplyMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-quick-reply-message.md), [`updates.channelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference.md), [`updates.channelDifferenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long.md), [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceSlice`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
