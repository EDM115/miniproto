---
title: "messages.forumTopics"
description: "Telegram type messages.forumTopics returning messages.ForumTopics."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.forumTopics"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa9ce6e95"
---

## Signature

```tl
messages.forumTopics#a9ce6e95 flags:# order_by_create_date:flags.0?true top_icons:flags.1?Vector<long> count:int topics:Vector<ForumTopic> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> pts:int = messages.ForumTopics;
```

## Result type

`messages.ForumTopics`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| order_by_create_date | flags.0?true | flags.0 | — |  |
| top_icons | flags.1?Vector<long> | flags.1 | — |  |
| count | int | — | — |  |
| topics | Vector<ForumTopic> | — | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |
| pts | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| order_by_create_date | 0 | Controlled by `flags`; present when this bit is set. |
| top_icons | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesForumTopics
```

Public access: `miniproto.raw.types.MessagesForumTopics`.

## Result family

[`messages.ForumTopics`](/reference/telegram/types/results/messages-forum-topics/)

## Relationships

- Result family: [`messages.ForumTopics`](/reference/telegram/types/results/messages-forum-topics/)
- Returned by: [`messages.getForumTopics()`](/reference/telegram/functions/messages/get-forum-topics/), [`messages.getForumTopicsByID()`](/reference/telegram/functions/messages/get-forum-topics-by-id/)

[Schema sources](/reference/telegram/#provenance)
