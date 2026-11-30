---
title: "contactBirthday"
description: "Telegram type contactBirthday returning ContactBirthday."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contactBirthday"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x1d998733"
---

## Signature

```tl
contactBirthday#1d998733 contact_id:long birthday:Birthday = ContactBirthday;
```

## Result type

`ContactBirthday`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| contact_id | long | — | — |  |
| birthday | Birthday | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactBirthday
```

Public access: `miniproto.raw.types.ContactBirthday`.

## Result family

[`ContactBirthday`](/reference/telegram/types/results/contact-birthday/)

## Relationships

- Result family: [`ContactBirthday`](/reference/telegram/types/results/contact-birthday/)
- Accepted by: [`contacts.contactBirthdays`](/reference/telegram/types/contacts/contact-birthdays/)

[Schema sources](/reference/telegram/#provenance)
