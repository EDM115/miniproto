---
title: "exportedChatlistInvite"
description: "Telegram type exportedChatlistInvite returning ExportedChatlistInvite."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "exportedChatlistInvite"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0c5181ac"
---

## Signature

```tl
exportedChatlistInvite#0c5181ac flags:# title:string url:string peers:Vector<Peer> = ExportedChatlistInvite;
```

## Result type

`ExportedChatlistInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| title | string | — | — |  |
| url | string | — | — |  |
| peers | Vector<Peer> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ExportedChatlistInvite
```

Public access: `miniproto.raw.types.ExportedChatlistInvite`.

## Result family

[`ExportedChatlistInvite`](/reference/telegram/types/results/exported-chatlist-invite/)

## Relationships

- Result family: [`ExportedChatlistInvite`](/reference/telegram/types/results/exported-chatlist-invite/)
- Accepted by: [`chatlists.exportedChatlistInvite`](/reference/telegram/types/chatlists/exported-chatlist-invite/), [`chatlists.exportedInvites`](/reference/telegram/types/chatlists/exported-invites/)
- Returned by: [`chatlists.editExportedInvite()`](/reference/telegram/functions/chatlists/edit-exported-invite/)

[Schema sources](/reference/telegram/#provenance)
