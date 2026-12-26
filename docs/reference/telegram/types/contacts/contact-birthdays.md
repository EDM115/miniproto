---
title: "contacts.contactBirthdays"
description: "Telegram type contacts.contactBirthdays returning contacts.ContactBirthdays."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contacts.contactBirthdays"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0x114ff30d"
---

## Signature

```tl
contacts.contactBirthdays#114ff30d contacts:Vector<ContactBirthday> users:Vector<User> = contacts.ContactBirthdays;
```

## Result type

`contacts.ContactBirthdays`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| contacts | Vector<ContactBirthday> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactsContactBirthdays
```

Public access: `miniproto.raw.types.ContactsContactBirthdays`.

## Result family

[`contacts.ContactBirthdays`](/reference/telegram/types/results/contacts-contact-birthdays/)

## Relationships

- Result family: [`contacts.ContactBirthdays`](/reference/telegram/types/results/contacts-contact-birthdays/)
- Returned by: [`contacts.getBirthdays()`](/reference/telegram/functions/contacts/get-birthdays/)

[Schema sources](/reference/telegram/#provenance)
