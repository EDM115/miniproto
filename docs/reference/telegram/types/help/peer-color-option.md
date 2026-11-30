---
title: "help.peerColorOption"
description: "Telegram type help.peerColorOption returning help.PeerColorOption."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.peerColorOption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 234
schema_source: "tdlib"
constructor_id: "0xadec6ebe"
---

## Signature

```tl
help.peerColorOption#adec6ebe flags:# hidden:flags.0?true color_id:int colors:flags.1?help.PeerColorSet dark_colors:flags.2?help.PeerColorSet channel_min_level:flags.3?int group_min_level:flags.4?int = help.PeerColorOption;
```

## Result type

`help.PeerColorOption`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| hidden | flags.0?true | flags.0 | — |  |
| color_id | int | — | — |  |
| colors | flags.1?help.PeerColorSet | flags.1 | — |  |
| dark_colors | flags.2?help.PeerColorSet | flags.2 | — |  |
| channel_min_level | flags.3?int | flags.3 | — |  |
| group_min_level | flags.4?int | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| hidden | 0 | Controlled by `flags`; present when this bit is set. |
| colors | 1 | Controlled by `flags`; present when this bit is set. |
| dark_colors | 2 | Controlled by `flags`; present when this bit is set. |
| channel_min_level | 3 | Controlled by `flags`; present when this bit is set. |
| group_min_level | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import HelpPeerColorOption
```

Public access: `miniproto.raw.types.HelpPeerColorOption`.

## Result family

[`help.PeerColorOption`](/reference/telegram/types/results/help-peer-color-option/)

## Relationships

- Result family: [`help.PeerColorOption`](/reference/telegram/types/results/help-peer-color-option/)
- Accepted by: [`help.peerColors`](/reference/telegram/types/help/peer-colors/)

[Schema sources](/reference/telegram/#provenance)
