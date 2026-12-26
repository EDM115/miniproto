# messages.chatInviteImporters

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-invite-importers/

## Signature

```tl
messages.chatInviteImporters#81b6b00a count:int importers:Vector<ChatInviteImporter> users:Vector<User> = messages.ChatInviteImporters;
```

## Result type

`messages.ChatInviteImporters`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| importers | Vector<ChatInviteImporter> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesChatInviteImporters
```

Public access: `miniproto.raw.types.MessagesChatInviteImporters`.

## Result family

[`messages.ChatInviteImporters`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chat-invite-importers.md)

## Relationships

- Result family: [`messages.ChatInviteImporters`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chat-invite-importers.md)
- Returned by: [`messages.getChatInviteImporters()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-chat-invite-importers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
