# contacts.importedContacts

Source: https://edm115.github.io/miniproto/reference/telegram/types/contacts/imported-contacts/

## Signature

```tl
contacts.importedContacts#77d01c3b imported:Vector<ImportedContact> popular_invites:Vector<PopularContact> retry_contacts:Vector<long> users:Vector<User> = contacts.ImportedContacts;
```

## Result type

`contacts.ImportedContacts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| imported | Vector<ImportedContact> | — | — |  |
| popular_invites | Vector<PopularContact> | — | — |  |
| retry_contacts | Vector<long> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsImportedContacts
```

Public access: `miniproto.raw.types.ContactsImportedContacts`.

## Result family

[`contacts.ImportedContacts`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-imported-contacts.md)

## Relationships

- Result family: [`contacts.ImportedContacts`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-imported-contacts.md)
- Returned by: [`contacts.importContacts()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/import-contacts.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
