---
title: "folderPeer"
description: "Telegram type folderPeer returning FolderPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "folderPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xe9baa668"
---

## Signature

```tl
folderPeer#e9baa668 peer:Peer folder_id:int = FolderPeer;
```

## Result type

`FolderPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| folder_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import FolderPeer
```

Public access: `miniproto.raw.types.FolderPeer`.

## Result family

[`FolderPeer`](/reference/telegram/types/results/folder-peer/)

## Relationships

- Result family: [`FolderPeer`](/reference/telegram/types/results/folder-peer/)
- Accepted by: [`updateFolderPeers`](/reference/telegram/types/base/update-folder-peers/)

[Schema sources](/reference/telegram/#provenance)
