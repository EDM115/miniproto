# contacts.blockedSlice

Source: https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked-slice/

## Signature

```tl
contacts.blockedSlice#e1664194 count:int blocked:Vector<PeerBlocked> chats:Vector<Chat> users:Vector<User> = contacts.Blocked;
```

## Result type

`contacts.Blocked`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| blocked | Vector<PeerBlocked> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsBlockedSlice
```

Public access: `miniproto.raw.types.ContactsBlockedSlice`.

## Result family

[`contacts.Blocked`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-blocked.md)

## Relationships

- Result family: [`contacts.Blocked`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-blocked.md)
- Related constructors: [`contacts.blocked`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/blocked.md)
- Returned by: [`contacts.getBlocked()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-blocked.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
