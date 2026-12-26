# messages.exportedChatInviteReplaced

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/exported-chat-invite-replaced/

## Signature

```tl
messages.exportedChatInviteReplaced#222600ef invite:ExportedChatInvite new_invite:ExportedChatInvite users:Vector<User> = messages.ExportedChatInvite;
```

## Result type

`messages.ExportedChatInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| invite | ExportedChatInvite | — | — |  |
| new_invite | ExportedChatInvite | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesExportedChatInviteReplaced
```

Public access: `miniproto.raw.types.MessagesExportedChatInviteReplaced`.

## Result family

[`messages.ExportedChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-exported-chat-invite.md)

## Relationships

- Result family: [`messages.ExportedChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-exported-chat-invite.md)
- Related constructors: [`messages.exportedChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/messages/exported-chat-invite.md)
- Returned by: [`messages.editExportedChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-exported-chat-invite.md), [`messages.getExportedChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-exported-chat-invite.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
