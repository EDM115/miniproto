# communities.peerLinkRequests

Source: https://edm115.github.io/miniproto/reference/telegram/types/communities/peer-link-requests/

## Signature

```tl
communities.peerLinkRequests#2244afad flags:# total_count:int requests:Vector<CommunityPeerRequest> next_offset:flags.0?string chats:Vector<Chat> users:Vector<User> = communities.PeerLinkRequests;
```

## Result type

`communities.PeerLinkRequests`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| total_count | int | — | — |  |
| requests | Vector<CommunityPeerRequest> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import CommunitiesPeerLinkRequests
```

Public access: `miniproto.raw.types.CommunitiesPeerLinkRequests`.

## Result family

[`communities.PeerLinkRequests`](https://edm115.github.io/miniproto/reference/telegram/types/results/communities-peer-link-requests.md)

## Relationships

- Result family: [`communities.PeerLinkRequests`](https://edm115.github.io/miniproto/reference/telegram/types/results/communities-peer-link-requests.md)
- Returned by: [`communities.getPeerLinkRequests()`](https://edm115.github.io/miniproto/reference/telegram/functions/communities/get-peer-link-requests.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
