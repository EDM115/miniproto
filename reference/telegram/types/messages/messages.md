# messages.messages

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/messages/

## Signature

```tl
messages.messages#1d73e7ea messages:Vector<Message> topics:Vector<ForumTopic> chats:Vector<Chat> users:Vector<User> = messages.Messages;
```

## Result type

`messages.Messages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| messages | Vector<Message> | — | — |  |
| topics | Vector<ForumTopic> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesMessages
```

Public access: `miniproto.raw.types.MessagesMessages`.

## Result family

[`messages.Messages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-messages.md)

## Relationships

- Result family: [`messages.Messages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-messages.md)
- Related constructors: [`messages.channelMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/channel-messages.md), [`messages.messagesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-not-modified.md), [`messages.messagesSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-slice.md)
- Returned by: [`channels.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-messages.md), [`channels.searchPosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/search-posts.md), [`messages.getHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-history.md), [`messages.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-messages.md), [`messages.getPersonalChannelHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-personal-channel-history.md), [`messages.getQuickReplyMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-quick-reply-messages.md), [`messages.getRecentLocations()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-recent-locations.md), [`messages.getReplies()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-replies.md), [`messages.getRichMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-rich-message.md), [`messages.getSavedHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-history.md), [`messages.getScheduledHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-scheduled-history.md), [`messages.getScheduledMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-scheduled-messages.md), [`messages.getUnreadMentions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-unread-mentions.md), [`messages.getUnreadPollVotes()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-unread-poll-votes.md), [`messages.getUnreadReactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-unread-reactions.md), [`messages.search()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search.md), [`messages.searchGlobal()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-global.md), [`messages.searchSentMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-sent-media.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
