---
title: "importedContact"
description: "Telegram type importedContact returning ImportedContact."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "importedContact"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc13e3c50"
---

## Signature

```tl
importedContact#c13e3c50 user_id:long client_id:long = ImportedContact;
```

## Result type

`ImportedContact`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| user_id | long | — | — |  |
| client_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import ImportedContact
```

Public access: `miniproto.raw.types.ImportedContact`.

## Result family

[`ImportedContact`](/reference/telegram/types/results/imported-contact/)

## Relationships

- Result family: [`ImportedContact`](/reference/telegram/types/results/imported-contact/)
- Accepted by: [`contacts.importedContacts`](/reference/telegram/types/contacts/imported-contacts/)

[Schema sources](/reference/telegram/#provenance)
