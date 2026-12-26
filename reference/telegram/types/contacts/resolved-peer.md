# contacts.resolvedPeer

Source: https://edm115.github.io/miniproto/reference/telegram/types/contacts/resolved-peer/

## Signature

```tl
contacts.resolvedPeer#7f077ad9 peer:Peer chats:Vector<Chat> users:Vector<User> = contacts.ResolvedPeer;
```

## Result type

`contacts.ResolvedPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsResolvedPeer
```

Public access: `miniproto.raw.types.ContactsResolvedPeer`.

## Result family

[`contacts.ResolvedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-resolved-peer.md)

## Relationships

- Result family: [`contacts.ResolvedPeer`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-resolved-peer.md)
- Returned by: [`contacts.resolvePhone()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/resolve-phone.md), [`contacts.resolveUsername()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/resolve-username.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
