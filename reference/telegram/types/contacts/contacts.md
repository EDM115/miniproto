# contacts.contacts

Source: https://edm115.github.io/miniproto/reference/telegram/types/contacts/contacts/

## Signature

```tl
contacts.contacts#eae87e42 contacts:Vector<Contact> saved_count:int users:Vector<User> = contacts.Contacts;
```

## Result type

`contacts.Contacts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| contacts | Vector<Contact> | — | — |  |
| saved_count | int | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsContacts
```

Public access: `miniproto.raw.types.ContactsContacts`.

## Result family

[`contacts.Contacts`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-contacts.md)

## Relationships

- Result family: [`contacts.Contacts`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-contacts.md)
- Related constructors: [`contacts.contactsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/contacts-not-modified.md)
- Returned by: [`contacts.getContacts()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-contacts.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
