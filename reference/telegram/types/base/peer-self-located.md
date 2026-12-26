# peerSelfLocated

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/peer-self-located/

## Signature

```tl
peerSelfLocated#f8ec284b expires:int = PeerLocated;
```

## Result type

`PeerLocated`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| expires | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PeerSelfLocated
```

Public access: `miniproto.raw.types.PeerSelfLocated`.

## Result family

[`PeerLocated`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-located.md)

## Relationships

- Result family: [`PeerLocated`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-located.md)
- Related constructors: [`peerLocated`](https://edm115.github.io/miniproto/reference/telegram/types/base/peer-located.md)
- Accepted by: [`updatePeerLocated`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-peer-located.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
