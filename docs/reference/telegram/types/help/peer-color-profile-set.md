---
title: "help.peerColorProfileSet"
description: "Telegram type help.peerColorProfileSet returning help.PeerColorSet."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.peerColorProfileSet"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 234
schema_source: "tdlib"
constructor_id: "0x767d61eb"
---

## Signature

```tl
help.peerColorProfileSet#767d61eb palette_colors:Vector<int> bg_colors:Vector<int> story_colors:Vector<int> = help.PeerColorSet;
```

## Result type

`help.PeerColorSet`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| palette_colors | Vector<int> | — | — |  |
| bg_colors | Vector<int> | — | — |  |
| story_colors | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpPeerColorProfileSet
```

Public access: `miniproto.raw.types.HelpPeerColorProfileSet`.

## Result family

[`help.PeerColorSet`](/reference/telegram/types/results/help-peer-color-set/)

## Relationships

- Result family: [`help.PeerColorSet`](/reference/telegram/types/results/help-peer-color-set/)
- Related constructors: [`help.peerColorSet`](/reference/telegram/types/help/peer-color-set/)
- Accepted by: [`help.peerColorOption`](/reference/telegram/types/help/peer-color-option/)

[Schema sources](/reference/telegram/#provenance)
