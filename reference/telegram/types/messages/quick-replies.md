# messages.quickReplies

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/quick-replies/

## Signature

```tl
messages.quickReplies#c68d6695 quick_replies:Vector<QuickReply> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = messages.QuickReplies;
```

## Result type

`messages.QuickReplies`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| quick_replies | Vector<QuickReply> | — | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesQuickReplies
```

Public access: `miniproto.raw.types.MessagesQuickReplies`.

## Result family

[`messages.QuickReplies`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-quick-replies.md)

## Relationships

- Result family: [`messages.QuickReplies`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-quick-replies.md)
- Related constructors: [`messages.quickRepliesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/quick-replies-not-modified.md)
- Returned by: [`messages.getQuickReplies()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-quick-replies.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
