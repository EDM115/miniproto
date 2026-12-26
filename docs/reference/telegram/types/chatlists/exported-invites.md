---
title: "chatlists.exportedInvites"
description: "Telegram type chatlists.exportedInvites returning chatlists.ExportedInvites."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatlists.exportedInvites"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "chatlists"
layer: 238
schema_source: "tdlib"
constructor_id: "0x10ab6dc7"
---

## Signature

```tl
chatlists.exportedInvites#10ab6dc7 invites:Vector<ExportedChatlistInvite> chats:Vector<Chat> users:Vector<User> = chatlists.ExportedInvites;
```

## Result type

`chatlists.ExportedInvites`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| invites | Vector<ExportedChatlistInvite> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatlistsExportedInvites
```

Public access: `miniproto.raw.types.ChatlistsExportedInvites`.

## Result family

[`chatlists.ExportedInvites`](/reference/telegram/types/results/chatlists-exported-invites/)

## Relationships

- Result family: [`chatlists.ExportedInvites`](/reference/telegram/types/results/chatlists-exported-invites/)
- Returned by: [`chatlists.getExportedInvites()`](/reference/telegram/functions/chatlists/get-exported-invites/)

[Schema sources](/reference/telegram/#provenance)
