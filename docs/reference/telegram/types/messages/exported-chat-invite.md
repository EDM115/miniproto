---
title: "messages.exportedChatInvite"
description: "Telegram type messages.exportedChatInvite returning messages.ExportedChatInvite."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.exportedChatInvite"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1871be50"
---

## Signature

```tl
messages.exportedChatInvite#1871be50 invite:ExportedChatInvite users:Vector<User> = messages.ExportedChatInvite;
```

## Result type

`messages.ExportedChatInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| invite | ExportedChatInvite | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesExportedChatInvite
```

Public access: `miniproto.raw.types.MessagesExportedChatInvite`.

## Result family

[`messages.ExportedChatInvite`](/reference/telegram/types/results/messages-exported-chat-invite/)

## Relationships

- Result family: [`messages.ExportedChatInvite`](/reference/telegram/types/results/messages-exported-chat-invite/)
- Related constructors: [`messages.exportedChatInviteReplaced`](/reference/telegram/types/messages/exported-chat-invite-replaced/)
- Returned by: [`messages.editExportedChatInvite()`](/reference/telegram/functions/messages/edit-exported-chat-invite/), [`messages.getExportedChatInvite()`](/reference/telegram/functions/messages/get-exported-chat-invite/)

[Schema sources](/reference/telegram/#provenance)
