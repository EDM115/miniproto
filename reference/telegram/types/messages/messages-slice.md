# messages.messagesSlice

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-slice/

## Signature

```tl
messages.messagesSlice#5f206716 flags:# inexact:flags.1?true count:int next_rate:flags.0?int offset_id_offset:flags.2?int search_flood:flags.3?SearchPostsFlood messages:Vector<Message> topics:Vector<ForumTopic> chats:Vector<Chat> users:Vector<User> = messages.Messages;
```

## Result type

`messages.Messages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| inexact | flags.1?true | flags.1 | — |  |
| count | int | — | — |  |
| next_rate | flags.0?int | flags.0 | — |  |
| offset_id_offset | flags.2?int | flags.2 | — |  |
| search_flood | flags.3?SearchPostsFlood | flags.3 | — |  |
| messages | Vector<Message> | — | — |  |
| topics | Vector<ForumTopic> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| inexact | 1 | Controlled by `flags`; present when this bit is set. |
| next_rate | 0 | Controlled by `flags`; present when this bit is set. |
| offset_id_offset | 2 | Controlled by `flags`; present when this bit is set. |
| search_flood | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesMessagesSlice
```

Public access: `miniproto.raw.types.MessagesMessagesSlice`.

## Result family

[`messages.Messages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-messages.md)

## Relationships

- Result family: [`messages.Messages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-messages.md)
- Related constructors: [`messages.channelMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/channel-messages.md), [`messages.messages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages.md), [`messages.messagesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-not-modified.md)
- Returned by: [`channels.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-messages.md), [`channels.searchPosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/search-posts.md), [`messages.getHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-history.md), [`messages.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-messages.md), [`messages.getPersonalChannelHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-personal-channel-history.md), [`messages.getQuickReplyMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-quick-reply-messages.md), [`messages.getRecentLocations()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-recent-locations.md), [`messages.getReplies()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-replies.md), [`messages.getRichMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-rich-message.md), [`messages.getSavedHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-history.md), [`messages.getScheduledHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-scheduled-history.md), [`messages.getScheduledMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-scheduled-messages.md), [`messages.getUnreadMentions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-unread-mentions.md), [`messages.getUnreadPollVotes()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-unread-poll-votes.md), [`messages.getUnreadReactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-unread-reactions.md), [`messages.search()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search.md), [`messages.searchGlobal()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-global.md), [`messages.searchSentMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-sent-media.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
