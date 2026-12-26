# messages.exportedChatInvites

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/exported-chat-invites/

## Signature

```tl
messages.exportedChatInvites#bdc62dcc count:int invites:Vector<ExportedChatInvite> users:Vector<User> = messages.ExportedChatInvites;
```

## Result type

`messages.ExportedChatInvites`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| invites | Vector<ExportedChatInvite> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesExportedChatInvites
```

Public access: `miniproto.raw.types.MessagesExportedChatInvites`.

## Result family

[`messages.ExportedChatInvites`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-exported-chat-invites.md)

## Relationships

- Result family: [`messages.ExportedChatInvites`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-exported-chat-invites.md)
- Returned by: [`messages.getExportedChatInvites()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-exported-chat-invites.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
