# messageReplyHeader

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-reply-header/

## Signature

```tl
messageReplyHeader#ddb5ab75 flags:# reply_to_scheduled:flags.2?true forum_topic:flags.3?true quote:flags.9?true reply_to_ephemeral:flags.13?true reply_to_msg_id:flags.4?int reply_to_peer_id:flags.0?Peer reply_from:flags.5?MessageFwdHeader reply_media:flags.8?MessageMedia reply_to_top_id:flags.1?int quote_text:flags.6?string quote_entities:flags.7?Vector<MessageEntity> quote_offset:flags.10?int todo_item_id:flags.11?int poll_option:flags.12?bytes quote_rich:flags.14?Vector<RichText> = MessageReplyHeader;
```

## Result type

`MessageReplyHeader`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| reply_to_scheduled | flags.2?true | flags.2 | — |  |
| forum_topic | flags.3?true | flags.3 | — |  |
| quote | flags.9?true | flags.9 | — |  |
| reply_to_ephemeral | flags.13?true | flags.13 | — |  |
| reply_to_msg_id | flags.4?int | flags.4 | — |  |
| reply_to_peer_id | flags.0?Peer | flags.0 | — |  |
| reply_from | flags.5?MessageFwdHeader | flags.5 | — |  |
| reply_media | flags.8?MessageMedia | flags.8 | — |  |
| reply_to_top_id | flags.1?int | flags.1 | — |  |
| quote_text | flags.6?string | flags.6 | — |  |
| quote_entities | flags.7?Vector<MessageEntity> | flags.7 | — |  |
| quote_offset | flags.10?int | flags.10 | — |  |
| todo_item_id | flags.11?int | flags.11 | — |  |
| poll_option | flags.12?bytes | flags.12 | — |  |
| quote_rich | flags.14?Vector<RichText> | flags.14 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| reply_to_scheduled | 2 | Controlled by `flags`; present when this bit is set. |
| forum_topic | 3 | Controlled by `flags`; present when this bit is set. |
| quote | 9 | Controlled by `flags`; present when this bit is set. |
| reply_to_ephemeral | 13 | Controlled by `flags`; present when this bit is set. |
| reply_to_msg_id | 4 | Controlled by `flags`; present when this bit is set. |
| reply_to_peer_id | 0 | Controlled by `flags`; present when this bit is set. |
| reply_from | 5 | Controlled by `flags`; present when this bit is set. |
| reply_media | 8 | Controlled by `flags`; present when this bit is set. |
| reply_to_top_id | 1 | Controlled by `flags`; present when this bit is set. |
| quote_text | 6 | Controlled by `flags`; present when this bit is set. |
| quote_entities | 7 | Controlled by `flags`; present when this bit is set. |
| quote_offset | 10 | Controlled by `flags`; present when this bit is set. |
| todo_item_id | 11 | Controlled by `flags`; present when this bit is set. |
| poll_option | 12 | Controlled by `flags`; present when this bit is set. |
| quote_rich | 14 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageReplyHeader
```

Public access: `miniproto.raw.types.MessageReplyHeader`.

## Result family

[`MessageReplyHeader`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-reply-header.md)

## Relationships

- Result family: [`MessageReplyHeader`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-reply-header.md)
- Related constructors: [`messageReplyStoryHeader`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-reply-story-header.md)
- Accepted by: [`ephemeralMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/ephemeral-message.md), [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md), [`messageService`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-service.md), [`updateShortChatMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-chat-message.md), [`updateShortMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
