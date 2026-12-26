# inputMessageCallbackQuery

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-callback-query/

## Signature

```tl
inputMessageCallbackQuery#acfa1a7e id:int query_id:long = InputMessage;
```

## Result type

`InputMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |
| query_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputMessageCallbackQuery
```

Public access: `miniproto.raw.types.InputMessageCallbackQuery`.

## Result family

[`InputMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-message.md)

## Relationships

- Result family: [`InputMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-message.md)
- Related constructors: [`inputMessageID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-id.md), [`inputMessagePinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-pinned.md), [`inputMessageReplyTo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-message-reply-to.md)
- Accepted by: [`channels.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-messages.md), [`messages.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-messages.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
