---
title: "messages.exportedChatInvites"
description: "Telegram type messages.exportedChatInvites returning messages.ExportedChatInvites."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.exportedChatInvites"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbdc62dcc"
---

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

[`messages.ExportedChatInvites`](/reference/telegram/types/results/messages-exported-chat-invites/)

## Relationships

- Result family: [`messages.ExportedChatInvites`](/reference/telegram/types/results/messages-exported-chat-invites/)
- Returned by: [`messages.getExportedChatInvites()`](/reference/telegram/functions/messages/get-exported-chat-invites/)

[Schema sources](/reference/telegram/#provenance)
