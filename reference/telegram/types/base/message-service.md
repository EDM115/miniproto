# messageService

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-service/

## Signature

```tl
messageService#7a800e0a flags:# out:flags.1?true mentioned:flags.4?true media_unread:flags.5?true reactions_are_possible:flags.9?true silent:flags.13?true post:flags.14?true legacy:flags.19?true id:int from_id:flags.8?Peer peer_id:Peer saved_peer_id:flags.28?Peer reply_to:flags.3?MessageReplyHeader date:int action:MessageAction reactions:flags.20?MessageReactions ttl_period:flags.25?int = Message;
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
| reactions_are_possible | flags.9?true | flags.9 | — |  |
| silent | flags.13?true | flags.13 | — |  |
| post | flags.14?true | flags.14 | — |  |
| legacy | flags.19?true | flags.19 | — |  |
| id | int | — | — |  |
| from_id | flags.8?Peer | flags.8 | — |  |
| peer_id | Peer | — | — |  |
| saved_peer_id | flags.28?Peer | flags.28 | — |  |
| reply_to | flags.3?MessageReplyHeader | flags.3 | — |  |
| date | int | — | — |  |
| action | MessageAction | — | — |  |
| reactions | flags.20?MessageReactions | flags.20 | — |  |
| ttl_period | flags.25?int | flags.25 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| out | 1 | Controlled by `flags`; present when this bit is set. |
| mentioned | 4 | Controlled by `flags`; present when this bit is set. |
| media_unread | 5 | Controlled by `flags`; present when this bit is set. |
| reactions_are_possible | 9 | Controlled by `flags`; present when this bit is set. |
| silent | 13 | Controlled by `flags`; present when this bit is set. |
| post | 14 | Controlled by `flags`; present when this bit is set. |
| legacy | 19 | Controlled by `flags`; present when this bit is set. |
| from_id | 8 | Controlled by `flags`; present when this bit is set. |
| saved_peer_id | 28 | Controlled by `flags`; present when this bit is set. |
| reply_to | 3 | Controlled by `flags`; present when this bit is set. |
| reactions | 20 | Controlled by `flags`; present when this bit is set. |
| ttl_period | 25 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageService
```

Public access: `miniproto.raw.types.MessageService`.

## Result family

[`Message`](https://edm115.github.io/miniproto/reference/telegram/types/results/message.md)

## Relationships

- Result family: [`Message`](https://edm115.github.io/miniproto/reference/telegram/types/results/message.md)
- Related constructors: [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md), [`messageEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-empty.md)
- Accepted by: [`channelAdminLogEventActionDeleteMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-delete-message.md), [`channelAdminLogEventActionEditMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-edit-message.md), [`channelAdminLogEventActionSendMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-send-message.md), [`channelAdminLogEventActionStopPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-stop-poll.md), [`channelAdminLogEventActionUpdatePinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-update-pinned.md), [`feed.feedMessages`](https://edm115.github.io/miniproto/reference/telegram/types/feed/feed-messages.md), [`feedItemMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/feed-item-message.md), [`feedItemMessageGroup`](https://edm115.github.io/miniproto/reference/telegram/types/base/feed-item-message-group.md), [`messages.channelMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/channel-messages.md), [`messages.dialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs.md), [`messages.dialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dialogs-slice.md), [`messages.discussionMessage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/discussion-message.md), [`messages.forumTopics`](https://edm115.github.io/miniproto/reference/telegram/types/messages/forum-topics.md), [`messages.messages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages.md), [`messages.messagesSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-slice.md), [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md), [`messages.quickReplies`](https://edm115.github.io/miniproto/reference/telegram/types/messages/quick-replies.md), [`messages.savedDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs.md), [`messages.savedDialogsSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-dialogs-slice.md), [`messages.searchResultsCalendar`](https://edm115.github.io/miniproto/reference/telegram/types/messages/search-results-calendar.md), [`publicForwardMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/public-forward-message.md), [`storyReactionPublicForward`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-reaction-public-forward.md), [`storyViewPublicForward`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-view-public-forward.md), [`updateBotEditBusinessMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-edit-business-message.md), [`updateBotGuestChatQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-guest-chat-query.md), [`updateBotNewBusinessMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-new-business-message.md), [`updateBusinessBotCallbackQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-business-bot-callback-query.md), [`updateChannelTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-channel-too-long.md), [`updateEditChannelMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-edit-channel-message.md), [`updateEditMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-edit-message.md), [`updateNewChannelMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-new-channel-message.md), [`updateNewMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-new-message.md), [`updateNewScheduledMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-new-scheduled-message.md), [`updateQuickReplyMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-quick-reply-message.md), [`updates.channelDifference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference.md), [`updates.channelDifferenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/channel-difference-too-long.md), [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceSlice`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
