# messages.forumTopics

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/forum-topics/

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

[`messages.ForumTopics`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-forum-topics.md)

## Relationships

- Result family: [`messages.ForumTopics`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-forum-topics.md)
- Returned by: [`messages.getForumTopics()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-forum-topics.md), [`messages.getForumTopicsByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-forum-topics-by-id.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
