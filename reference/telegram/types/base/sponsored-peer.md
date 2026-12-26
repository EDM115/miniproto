# sponsoredPeer

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/sponsored-peer/

## Signature

```tl
sponsoredPeer#c69708d3 flags:# random_id:bytes peer:Peer sponsor_info:flags.0?string additional_info:flags.1?string = SponsoredPeer;
```

## Result type

`SponsoredPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| random_id | bytes | — | — |  |
| peer | Peer | — | — |  |
| sponsor_info | flags.0?string | flags.0 | — |  |
| additional_info | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| sponsor_info | 0 | Controlled by `flags`; present when this bit is set. |
| additional_info | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SponsoredPeer
```

Public access: `miniproto.raw.types.SponsoredPeer`.

## Result family

[`SponsoredPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/sponsored-peer.md)

## Relationships

- Result family: [`SponsoredPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/sponsored-peer.md)
- Accepted by: [`contacts.sponsoredPeers`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/sponsored-peers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
