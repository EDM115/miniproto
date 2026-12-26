# communityPeerRequest

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/community-peer-request/

## Signature

```tl
communityPeerRequest#7beafa85 flags:# visible:flags.0?true peer:Peer requested_by:long date:int = CommunityPeerRequest;
```

## Result type

`CommunityPeerRequest`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| visible | flags.0?true | flags.0 | — |  |
| peer | Peer | — | — |  |
| requested_by | long | — | — |  |
| date | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| visible | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import CommunityPeerRequest
```

Public access: `miniproto.raw.types.CommunityPeerRequest`.

## Result family

[`CommunityPeerRequest`](https://edm115.github.io/miniproto/reference/telegram/types/results/community-peer-request.md)

## Relationships

- Result family: [`CommunityPeerRequest`](https://edm115.github.io/miniproto/reference/telegram/types/results/community-peer-request.md)
- Accepted by: [`communities.peerLinkRequests`](https://edm115.github.io/miniproto/reference/telegram/types/communities/peer-link-requests.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
