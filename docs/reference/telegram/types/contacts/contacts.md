---
title: "contacts.contacts"
description: "Telegram type contacts.contacts returning contacts.Contacts."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.contacts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0xeae87e42"
---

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

[`contacts.Contacts`](/reference/telegram/types/results/contacts-contacts/)

## Relationships

- Result family: [`contacts.Contacts`](/reference/telegram/types/results/contacts-contacts/)
- Related constructors: [`contacts.contactsNotModified`](/reference/telegram/types/contacts/contacts-not-modified/)
- Returned by: [`contacts.getContacts()`](/reference/telegram/functions/contacts/get-contacts/)

[Schema sources](/reference/telegram/#provenance)
