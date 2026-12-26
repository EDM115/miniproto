# inputMessageReplyTo

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-reply-to/

## Signature

```tl
inputMessageReplyTo#bad88395 id:int = InputMessage;
```

## Result type

`InputMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputMessageReplyTo
```

Public access: `miniproto.raw.types.InputMessageReplyTo`.

## Result family

[`InputMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-message.md)

## Relationships

- Result family: [`InputMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-message.md)
- Related constructors: [`inputMessageCallbackQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-callback-query.md), [`inputMessageID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-id.md), [`inputMessagePinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-pinned.md)
- Accepted by: [`channels.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-messages.md), [`messages.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-messages.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
