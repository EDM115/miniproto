---
title: "chatInviteImporter"
description: "Telegram type chatInviteImporter returning ChatInviteImporter."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatInviteImporter"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x8c5adfd9"
---

## Signature

```tl
chatInviteImporter#8c5adfd9 flags:# requested:flags.0?true via_chatlist:flags.3?true user_id:long date:int about:flags.2?string approved_by:flags.1?long = ChatInviteImporter;
```

## Result type

`ChatInviteImporter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| requested | flags.0?true | flags.0 | — |  |
| via_chatlist | flags.3?true | flags.3 | — |  |
| user_id | long | — | — |  |
| date | int | — | — |  |
| about | flags.2?string | flags.2 | — |  |
| approved_by | flags.1?long | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| requested | 0 | Controlled by `flags`; present when this bit is set. |
| via_chatlist | 3 | Controlled by `flags`; present when this bit is set. |
| about | 2 | Controlled by `flags`; present when this bit is set. |
| approved_by | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatInviteImporter
```

Public access: `miniproto.raw.types.ChatInviteImporter`.

## Result family

[`ChatInviteImporter`](/reference/telegram/types/results/chat-invite-importer/)

## Relationships

- Result family: [`ChatInviteImporter`](/reference/telegram/types/results/chat-invite-importer/)
- Accepted by: [`messages.chatInviteImporters`](/reference/telegram/types/messages/chat-invite-importers/)

[Schema sources](/reference/telegram/#provenance)
