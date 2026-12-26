---
title: "messages.messagesSlice"
description: "Telegram type messages.messagesSlice returning messages.Messages."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.messagesSlice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5f206716"
---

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

[`messages.Messages`](/reference/telegram/types/results/messages-messages/)

## Relationships

- Result family: [`messages.Messages`](/reference/telegram/types/results/messages-messages/)
- Related constructors: [`messages.channelMessages`](/reference/telegram/types/messages/channel-messages/), [`messages.messages`](/reference/telegram/types/messages/messages/), [`messages.messagesNotModified`](/reference/telegram/types/messages/messages-not-modified/)
- Returned by: [`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/), [`channels.searchPosts()`](/reference/telegram/functions/channels/search-posts/), [`messages.getHistory()`](/reference/telegram/functions/messages/get-history/), [`messages.getMessages()`](/reference/telegram/functions/messages/get-messages/), [`messages.getPersonalChannelHistory()`](/reference/telegram/functions/messages/get-personal-channel-history/), [`messages.getQuickReplyMessages()`](/reference/telegram/functions/messages/get-quick-reply-messages/), [`messages.getRecentLocations()`](/reference/telegram/functions/messages/get-recent-locations/), [`messages.getReplies()`](/reference/telegram/functions/messages/get-replies/), [`messages.getRichMessage()`](/reference/telegram/functions/messages/get-rich-message/), [`messages.getSavedHistory()`](/reference/telegram/functions/messages/get-saved-history/), [`messages.getScheduledHistory()`](/reference/telegram/functions/messages/get-scheduled-history/), [`messages.getScheduledMessages()`](/reference/telegram/functions/messages/get-scheduled-messages/), [`messages.getUnreadMentions()`](/reference/telegram/functions/messages/get-unread-mentions/), [`messages.getUnreadPollVotes()`](/reference/telegram/functions/messages/get-unread-poll-votes/), [`messages.getUnreadReactions()`](/reference/telegram/functions/messages/get-unread-reactions/), [`messages.search()`](/reference/telegram/functions/messages/search/), [`messages.searchGlobal()`](/reference/telegram/functions/messages/search-global/), [`messages.searchSentMedia()`](/reference/telegram/functions/messages/search-sent-media/)

[Schema sources](/reference/telegram/#provenance)
