# messageReplyStoryHeader

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-reply-story-header/

## Signature

```tl
messageReplyStoryHeader#0e5af939 peer:Peer story_id:int = MessageReplyHeader;
```

## Result type

`MessageReplyHeader`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| story_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessageReplyStoryHeader
```

Public access: `miniproto.raw.types.MessageReplyStoryHeader`.

## Result family

[`MessageReplyHeader`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-reply-header.md)

## Relationships

- Result family: [`MessageReplyHeader`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-reply-header.md)
- Related constructors: [`messageReplyHeader`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-reply-header.md)
- Accepted by: [`ephemeralMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/ephemeral-message.md), [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md), [`messageService`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-service.md), [`updateShortChatMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-chat-message.md), [`updateShortMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-short-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
