# peerLocated

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/peer-located/

## Signature

```tl
peerLocated#ca461b5d peer:Peer expires:int distance:int = PeerLocated;
```

## Result type

`PeerLocated`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| expires | int | — | — |  |
| distance | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PeerLocated
```

Public access: `miniproto.raw.types.PeerLocated`.

## Result family

[`PeerLocated`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-located.md)

## Relationships

- Result family: [`PeerLocated`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-located.md)
- Related constructors: [`peerSelfLocated`](https://edm115.github.io/miniproto/reference/telegram/types/base/peer-self-located.md)
- Accepted by: [`updatePeerLocated`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-peer-located.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
