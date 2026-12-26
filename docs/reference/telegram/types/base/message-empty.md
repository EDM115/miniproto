---
title: "messageEmpty"
description: "Telegram type messageEmpty returning Message."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messageEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x90a6ca84"
---

## Signature

```tl
messageEmpty#90a6ca84 flags:# id:int peer_id:flags.0?Peer = Message;
```

## Result type

`Message`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | int | — | — |  |
| peer_id | flags.0?Peer | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| peer_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageEmpty
```

Public access: `miniproto.raw.types.MessageEmpty`.

## Result family

[`Message`](/reference/telegram/types/results/message/)

## Relationships

- Result family: [`Message`](/reference/telegram/types/results/message/)
- Related constructors: [`message`](/reference/telegram/types/base/message/), [`messageService`](/reference/telegram/types/base/message-service/)
- Accepted by: [`channelAdminLogEventActionDeleteMessage`](/reference/telegram/types/base/channel-admin-log-event-action-delete-message/), [`channelAdminLogEventActionEditMessage`](/reference/telegram/types/base/channel-admin-log-event-action-edit-message/), [`channelAdminLogEventActionSendMessage`](/reference/telegram/types/base/channel-admin-log-event-action-send-message/), [`channelAdminLogEventActionStopPoll`](/reference/telegram/types/base/channel-admin-log-event-action-stop-poll/), [`channelAdminLogEventActionUpdatePinned`](/reference/telegram/types/base/channel-admin-log-event-action-update-pinned/), [`feed.feedMessages`](/reference/telegram/types/feed/feed-messages/), [`feedItemMessage`](/reference/telegram/types/base/feed-item-message/), [`feedItemMessageGroup`](/reference/telegram/types/base/feed-item-message-group/), [`messages.channelMessages`](/reference/telegram/types/messages/channel-messages/), [`messages.dialogs`](/reference/telegram/types/messages/dialogs/), [`messages.dialogsSlice`](/reference/telegram/types/messages/dialogs-slice/), [`messages.discussionMessage`](/reference/telegram/types/messages/discussion-message/), [`messages.forumTopics`](/reference/telegram/types/messages/forum-topics/), [`messages.messages`](/reference/telegram/types/messages/messages/), [`messages.messagesSlice`](/reference/telegram/types/messages/messages-slice/), [`messages.peerDialogs`](/reference/telegram/types/messages/peer-dialogs/), [`messages.quickReplies`](/reference/telegram/types/messages/quick-replies/), [`messages.savedDialogs`](/reference/telegram/types/messages/saved-dialogs/), [`messages.savedDialogsSlice`](/reference/telegram/types/messages/saved-dialogs-slice/), [`messages.searchResultsCalendar`](/reference/telegram/types/messages/search-results-calendar/), [`publicForwardMessage`](/reference/telegram/types/base/public-forward-message/), [`storyReactionPublicForward`](/reference/telegram/types/base/story-reaction-public-forward/), [`storyViewPublicForward`](/reference/telegram/types/base/story-view-public-forward/), [`updateBotEditBusinessMessage`](/reference/telegram/types/base/update-bot-edit-business-message/), [`updateBotGuestChatQuery`](/reference/telegram/types/base/update-bot-guest-chat-query/), [`updateBotNewBusinessMessage`](/reference/telegram/types/base/update-bot-new-business-message/), [`updateBusinessBotCallbackQuery`](/reference/telegram/types/base/update-business-bot-callback-query/), [`updateChannelTooLong`](/reference/telegram/types/base/update-channel-too-long/), [`updateEditChannelMessage`](/reference/telegram/types/base/update-edit-channel-message/), [`updateEditMessage`](/reference/telegram/types/base/update-edit-message/), [`updateNewChannelMessage`](/reference/telegram/types/base/update-new-channel-message/), [`updateNewMessage`](/reference/telegram/types/base/update-new-message/), [`updateNewScheduledMessage`](/reference/telegram/types/base/update-new-scheduled-message/), [`updateQuickReplyMessage`](/reference/telegram/types/base/update-quick-reply-message/), [`updates.channelDifference`](/reference/telegram/types/updates/channel-difference/), [`updates.channelDifferenceTooLong`](/reference/telegram/types/updates/channel-difference-too-long/), [`updates.difference`](/reference/telegram/types/updates/difference/), [`updates.differenceSlice`](/reference/telegram/types/updates/difference-slice/)

[Schema sources](/reference/telegram/#provenance)
