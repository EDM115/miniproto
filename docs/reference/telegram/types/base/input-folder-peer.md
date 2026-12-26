---
title: "inputFolderPeer"
description: "Telegram type inputFolderPeer returning InputFolderPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputFolderPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfbd2c296"
---

## Signature

```tl
inputFolderPeer#fbd2c296 peer:InputPeer folder_id:int = InputFolderPeer;
```

## Result type

`InputFolderPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPeer | — | — |  |
| folder_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputFolderPeer
```

Public access: `miniproto.raw.types.InputFolderPeer`.

## Result family

[`InputFolderPeer`](/reference/telegram/types/results/input-folder-peer/)

## Relationships

- Result family: [`InputFolderPeer`](/reference/telegram/types/results/input-folder-peer/)
- Accepted by: [`folders.editPeerFolders()`](/reference/telegram/functions/folders/edit-peer-folders/)

[Schema sources](/reference/telegram/#provenance)
