---
title: "chatlists.exportedChatlistInvite"
description: "Telegram type chatlists.exportedChatlistInvite returning chatlists.ExportedChatlistInvite."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatlists.exportedChatlistInvite"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "chatlists"
layer: 238
schema_source: "tdlib"
constructor_id: "0x10e6e3a6"
---

## Signature

```tl
chatlists.exportedChatlistInvite#10e6e3a6 filter:DialogFilter invite:ExportedChatlistInvite = chatlists.ExportedChatlistInvite;
```

## Result type

`chatlists.ExportedChatlistInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| filter | DialogFilter | — | — |  |
| invite | ExportedChatlistInvite | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatlistsExportedChatlistInvite
```

Public access: `miniproto.raw.types.ChatlistsExportedChatlistInvite`.

## Result family

[`chatlists.ExportedChatlistInvite`](/reference/telegram/types/results/chatlists-exported-chatlist-invite/)

## Relationships

- Result family: [`chatlists.ExportedChatlistInvite`](/reference/telegram/types/results/chatlists-exported-chatlist-invite/)
- Returned by: [`chatlists.exportChatlistInvite()`](/reference/telegram/functions/chatlists/export-chatlist-invite/)

[Schema sources](/reference/telegram/#provenance)
