---
title: "contacts.importedContacts"
description: "Telegram type contacts.importedContacts returning contacts.ImportedContacts."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.importedContacts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0x77d01c3b"
---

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

[`contacts.ImportedContacts`](/reference/telegram/types/results/contacts-imported-contacts/)

## Relationships

- Result family: [`contacts.ImportedContacts`](/reference/telegram/types/results/contacts-imported-contacts/)
- Returned by: [`contacts.importContacts()`](/reference/telegram/functions/contacts/import-contacts/)

[Schema sources](/reference/telegram/#provenance)
