# messages.messageViews

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/message-views/

## Signature

```tl
messages.messageViews#b6c4f543 views:Vector<MessageViews> chats:Vector<Chat> users:Vector<User> = messages.MessageViews;
```

## Result type

`messages.MessageViews`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| views | Vector<MessageViews> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesMessageViews
```

Public access: `miniproto.raw.types.MessagesMessageViews`.

## Result family

[`messages.MessageViews`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-message-views.md)

## Relationships

- Result family: [`messages.MessageViews`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-message-views.md)
- Returned by: [`messages.getMessagesViews()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-messages-views.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
