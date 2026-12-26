# communityPeer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/community-peer/

## Signature

```tl
communityPeer#76141ebd flags:# can_view_history:flags.2?true visible:flags.0?Bool peer:Peer = CommunityPeer;
```

## Result type

`CommunityPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| can_view_history | flags.2?true | flags.2 | — |  |
| visible | flags.0?Bool | flags.0 | — |  |
| peer | Peer | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_view_history | 2 | Controlled by `flags`; present when this bit is set. |
| visible | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import CommunityPeer
```

Public access: `miniproto.raw.types.CommunityPeer`.

## Result family

[`CommunityPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/community-peer.md)

## Relationships

- Result family: [`CommunityPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/community-peer.md)
- Accepted by: [`communityFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/community-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
