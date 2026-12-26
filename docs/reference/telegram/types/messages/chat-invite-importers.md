---
title: "messages.chatInviteImporters"
description: "Telegram type messages.chatInviteImporters returning messages.ChatInviteImporters."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.chatInviteImporters"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x81b6b00a"
---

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

[`messages.ChatInviteImporters`](/reference/telegram/types/results/messages-chat-invite-importers/)

## Relationships

- Result family: [`messages.ChatInviteImporters`](/reference/telegram/types/results/messages-chat-invite-importers/)
- Returned by: [`messages.getChatInviteImporters()`](/reference/telegram/functions/messages/get-chat-invite-importers/)

[Schema sources](/reference/telegram/#provenance)
