---
title: "messages.exportedChatInviteReplaced"
description: "Telegram type messages.exportedChatInviteReplaced returning messages.ExportedChatInvite."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.exportedChatInviteReplaced"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x222600ef"
---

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

[`messages.ExportedChatInvite`](/reference/telegram/types/results/messages-exported-chat-invite/)

## Relationships

- Result family: [`messages.ExportedChatInvite`](/reference/telegram/types/results/messages-exported-chat-invite/)
- Related constructors: [`messages.exportedChatInvite`](/reference/telegram/types/messages/exported-chat-invite/)
- Returned by: [`messages.editExportedChatInvite()`](/reference/telegram/functions/messages/edit-exported-chat-invite/), [`messages.getExportedChatInvite()`](/reference/telegram/functions/messages/get-exported-chat-invite/)

[Schema sources](/reference/telegram/#provenance)
