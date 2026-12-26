# contacts.found

Source: https://edm115.github.io/miniproto/reference/telegram/types/contacts/found/

## Signature

```tl
contacts.found#b3134d9d my_results:Vector<Peer> results:Vector<Peer> chats:Vector<Chat> users:Vector<User> = contacts.Found;
```

## Result type

`contacts.Found`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| my_results | Vector<Peer> | — | — |  |
| results | Vector<Peer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsFound
```

Public access: `miniproto.raw.types.ContactsFound`.

## Result family

[`contacts.Found`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-found.md)

## Relationships

- Result family: [`contacts.Found`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-found.md)
- Returned by: [`contacts.search()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/search.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
