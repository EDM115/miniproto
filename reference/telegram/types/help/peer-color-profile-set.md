# help.peerColorProfileSet

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/peer-color-profile-set/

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

[`help.PeerColorSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-peer-color-set.md)

## Relationships

- Result family: [`help.PeerColorSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-peer-color-set.md)
- Related constructors: [`help.peerColorSet`](https://edm115.github.io/miniproto/reference/telegram/types/help/peer-color-set.md)
- Accepted by: [`help.peerColorOption`](https://edm115.github.io/miniproto/reference/telegram/types/help/peer-color-option.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
