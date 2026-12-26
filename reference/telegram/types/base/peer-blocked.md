# peerBlocked

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/peer-blocked/

## Signature

```tl
peerBlocked#e8fd8014 peer_id:Peer date:int = PeerBlocked;
```

## Result type

`PeerBlocked`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer_id | Peer | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PeerBlocked
```

Public access: `miniproto.raw.types.PeerBlocked`.

## Result family

[`PeerBlocked`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-blocked.md)

## Relationships

- Result family: [`PeerBlocked`](https://edm115.github.io/miniproto/reference/telegram/types/results/peer-blocked.md)
- Accepted by: [`contacts.blocked`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked.md), [`contacts.blockedSlice`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked-slice.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
