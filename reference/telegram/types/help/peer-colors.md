# help.peerColors

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/peer-colors/

## Signature

```tl
help.peerColors#00f8ed08 hash:int colors:Vector<help.PeerColorOption> = help.PeerColors;
```

## Result type

`help.PeerColors`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| colors | Vector<help.PeerColorOption> | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpPeerColors
```

Public access: `miniproto.raw.types.HelpPeerColors`.

## Result family

[`help.PeerColors`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-peer-colors.md)

## Relationships

- Result family: [`help.PeerColors`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-peer-colors.md)
- Related constructors: [`help.peerColorsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/help/peer-colors-not-modified.md)
- Returned by: [`help.getPeerColors()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-peer-colors.md), [`help.getPeerProfileColors()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-peer-profile-colors.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
