---
title: "messages.channelMessages"
description: "Telegram type messages.channelMessages returning messages.Messages."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.channelMessages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc776ba4e"
---

## Signature

```tl
messages.channelMessages#c776ba4e flags:# inexact:flags.1?true pts:int count:int offset_id_offset:flags.2?int messages:Vector<Message> topics:Vector<ForumTopic> chats:Vector<Chat> users:Vector<User> = messages.Messages;
```

## Result type

`messages.Messages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| inexact | flags.1?true | flags.1 | — |  |
| pts | int | — | — |  |
| count | int | — | — |  |
| offset_id_offset | flags.2?int | flags.2 | — |  |
| messages | Vector<Message> | — | — |  |
| topics | Vector<ForumTopic> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| inexact | 1 | Controlled by `flags`; present when this bit is set. |
| offset_id_offset | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesChannelMessages
```

Public access: `miniproto.raw.types.MessagesChannelMessages`.

## Result family

[`messages.Messages`](/reference/telegram/types/results/messages-messages/)

## Relationships

- Result family: [`messages.Messages`](/reference/telegram/types/results/messages-messages/)
- Related constructors: [`messages.messages`](/reference/telegram/types/messages/messages/), [`messages.messagesNotModified`](/reference/telegram/types/messages/messages-not-modified/), [`messages.messagesSlice`](/reference/telegram/types/messages/messages-slice/)
- Returned by: [`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/), [`channels.searchPosts()`](/reference/telegram/functions/channels/search-posts/), [`messages.getHistory()`](/reference/telegram/functions/messages/get-history/), [`messages.getMessages()`](/reference/telegram/functions/messages/get-messages/), [`messages.getPersonalChannelHistory()`](/reference/telegram/functions/messages/get-personal-channel-history/), [`messages.getQuickReplyMessages()`](/reference/telegram/functions/messages/get-quick-reply-messages/), [`messages.getRecentLocations()`](/reference/telegram/functions/messages/get-recent-locations/), [`messages.getReplies()`](/reference/telegram/functions/messages/get-replies/), [`messages.getRichMessage()`](/reference/telegram/functions/messages/get-rich-message/), [`messages.getSavedHistory()`](/reference/telegram/functions/messages/get-saved-history/), [`messages.getScheduledHistory()`](/reference/telegram/functions/messages/get-scheduled-history/), [`messages.getScheduledMessages()`](/reference/telegram/functions/messages/get-scheduled-messages/), [`messages.getUnreadMentions()`](/reference/telegram/functions/messages/get-unread-mentions/), [`messages.getUnreadPollVotes()`](/reference/telegram/functions/messages/get-unread-poll-votes/), [`messages.getUnreadReactions()`](/reference/telegram/functions/messages/get-unread-reactions/), [`messages.search()`](/reference/telegram/functions/messages/search/), [`messages.searchGlobal()`](/reference/telegram/functions/messages/search-global/), [`messages.searchSentMedia()`](/reference/telegram/functions/messages/search-sent-media/)

[Schema sources](/reference/telegram/#provenance)
