# contacts.blocked

Source: https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked/

## Signature

```tl
contacts.blocked#0ade1591 blocked:Vector<PeerBlocked> chats:Vector<Chat> users:Vector<User> = contacts.Blocked;
```

## Result type

`contacts.Blocked`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| blocked | Vector<PeerBlocked> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsBlocked
```

Public access: `miniproto.raw.types.ContactsBlocked`.

## Result family

[`contacts.Blocked`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-blocked.md)

## Relationships

- Result family: [`contacts.Blocked`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-blocked.md)
- Related constructors: [`contacts.blockedSlice`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked-slice.md)
- Returned by: [`contacts.getBlocked()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-blocked.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
