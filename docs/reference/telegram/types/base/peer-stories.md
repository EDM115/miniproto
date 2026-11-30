---
title: "peerStories"
description: "Telegram type peerStories returning PeerStories."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "peerStories"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x9a35e999"
---

## Signature

```tl
peerStories#9a35e999 flags:# peer:Peer max_read_id:flags.0?int stories:Vector<StoryItem> = PeerStories;
```

## Result type

`PeerStories`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| peer | Peer | — | — |  |
| max_read_id | flags.0?int | flags.0 | — |  |
| stories | Vector<StoryItem> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| max_read_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PeerStories
```

Public access: `miniproto.raw.types.PeerStories`.

## Result family

[`PeerStories`](/reference/telegram/types/results/peer-stories/)

## Relationships

- Result family: [`PeerStories`](/reference/telegram/types/results/peer-stories/)
- Accepted by: [`channelFull`](/reference/telegram/types/base/channel-full/), [`stories.allStories`](/reference/telegram/types/stories/all-stories/), [`stories.peerStories`](/reference/telegram/types/stories/peer-stories/), [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
