# messages.discussionMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/discussion-message/

## Signature

```tl
messages.discussionMessage#a6341782 flags:# messages:Vector<Message> max_id:flags.0?int read_inbox_max_id:flags.1?int read_outbox_max_id:flags.2?int unread_count:int chats:Vector<Chat> users:Vector<User> = messages.DiscussionMessage;
```

## Result type

`messages.DiscussionMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| messages | Vector<Message> | — | — |  |
| max_id | flags.0?int | flags.0 | — |  |
| read_inbox_max_id | flags.1?int | flags.1 | — |  |
| read_outbox_max_id | flags.2?int | flags.2 | — |  |
| unread_count | int | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| max_id | 0 | Controlled by `flags`; present when this bit is set. |
| read_inbox_max_id | 1 | Controlled by `flags`; present when this bit is set. |
| read_outbox_max_id | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesDiscussionMessage
```

Public access: `miniproto.raw.types.MessagesDiscussionMessage`.

## Result family

[`messages.DiscussionMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-discussion-message.md)

## Relationships

- Result family: [`messages.DiscussionMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-discussion-message.md)
- Returned by: [`messages.getDiscussionMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-discussion-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
