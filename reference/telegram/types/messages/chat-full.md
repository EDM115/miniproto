# messages.chatFull

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-full/

## Signature

```tl
messages.chatFull#e5d7d19c full_chat:ChatFull chats:Vector<Chat> users:Vector<User> = messages.ChatFull;
```

## Result type

`messages.ChatFull`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| full_chat | ChatFull | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesChatFull
```

Public access: `miniproto.raw.types.MessagesChatFull`.

## Result family

[`messages.ChatFull`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chat-full.md)

## Relationships

- Result family: [`messages.ChatFull`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chat-full.md)
- Returned by: [`channels.getFullChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-full-channel.md), [`messages.getFullChat()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-full-chat.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
