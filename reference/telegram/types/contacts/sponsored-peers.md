# contacts.sponsoredPeers

Source: https://edm115.github.io/miniproto/reference/telegram/types/contacts/sponsored-peers/

## Signature

```tl
contacts.sponsoredPeers#eb032884 peers:Vector<SponsoredPeer> chats:Vector<Chat> users:Vector<User> = contacts.SponsoredPeers;
```

## Result type

`contacts.SponsoredPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peers | Vector<SponsoredPeer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsSponsoredPeers
```

Public access: `miniproto.raw.types.ContactsSponsoredPeers`.

## Result family

[`contacts.SponsoredPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-sponsored-peers.md)

## Relationships

- Result family: [`contacts.SponsoredPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-sponsored-peers.md)
- Related constructors: [`contacts.sponsoredPeersEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/sponsored-peers-empty.md)
- Returned by: [`contacts.getSponsoredPeers()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-sponsored-peers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
