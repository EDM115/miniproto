# messages.inactiveChats

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/inactive-chats/

## Signature

```tl
messages.inactiveChats#a927fec5 dates:Vector<int> chats:Vector<Chat> users:Vector<User> = messages.InactiveChats;
```

## Result type

`messages.InactiveChats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dates | Vector<int> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesInactiveChats
```

Public access: `miniproto.raw.types.MessagesInactiveChats`.

## Result family

[`messages.InactiveChats`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-inactive-chats.md)

## Relationships

- Result family: [`messages.InactiveChats`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-inactive-chats.md)
- Returned by: [`channels.getInactiveChannels()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-inactive-channels.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
