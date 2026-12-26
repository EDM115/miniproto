# contacts.topPeers

Source: https://edm115.github.io/miniproto/reference/telegram/types/contacts/top-peers/

## Signature

```tl
contacts.topPeers#70b772a8 categories:Vector<TopPeerCategoryPeers> chats:Vector<Chat> users:Vector<User> = contacts.TopPeers;
```

## Result type

`contacts.TopPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| categories | Vector<TopPeerCategoryPeers> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsTopPeers
```

Public access: `miniproto.raw.types.ContactsTopPeers`.

## Result family

[`contacts.TopPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-top-peers.md)

## Relationships

- Result family: [`contacts.TopPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-top-peers.md)
- Related constructors: [`contacts.topPeersDisabled`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/top-peers-disabled.md), [`contacts.topPeersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/top-peers-not-modified.md)
- Returned by: [`contacts.getTopPeers()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-top-peers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
