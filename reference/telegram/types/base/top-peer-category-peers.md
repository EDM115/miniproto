# topPeerCategoryPeers

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/top-peer-category-peers/

## Signature

```tl
topPeerCategoryPeers#fb834291 category:TopPeerCategory count:int peers:Vector<TopPeer> = TopPeerCategoryPeers;
```

## Result type

`TopPeerCategoryPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| category | TopPeerCategory | — | — |  |
| count | int | — | — |  |
| peers | Vector<TopPeer> | — | — |  |

## Python binding

```python
from miniproto.raw.types import TopPeerCategoryPeers
```

Public access: `miniproto.raw.types.TopPeerCategoryPeers`.

## Result family

[`TopPeerCategoryPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/top-peer-category-peers.md)

## Relationships

- Result family: [`TopPeerCategoryPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/top-peer-category-peers.md)
- Accepted by: [`contacts.topPeers`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/top-peers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
