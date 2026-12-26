# peerStories

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/peer-stories/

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

[`PeerStories`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-stories.md)

## Relationships

- Result family: [`PeerStories`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-stories.md)
- Accepted by: [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md), [`stories.allStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/all-stories.md), [`stories.peerStories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/peer-stories.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
