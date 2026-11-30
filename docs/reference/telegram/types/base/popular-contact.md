---
title: "popularContact"
description: "Telegram type popularContact returning PopularContact."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "popularContact"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x5ce14175"
---

## Signature

```tl
popularContact#5ce14175 client_id:long importers:int = PopularContact;
```

## Result type

`PopularContact`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| client_id | long | — | — |  |
| importers | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import PopularContact
```

Public access: `miniproto.raw.types.PopularContact`.

## Result family

[`PopularContact`](/reference/telegram/types/results/popular-contact/)

## Relationships

- Result family: [`PopularContact`](/reference/telegram/types/results/popular-contact/)
- Accepted by: [`contacts.importedContacts`](/reference/telegram/types/contacts/imported-contacts/)

[Schema sources](/reference/telegram/#provenance)
