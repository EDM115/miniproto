---
title: "savedPhoneContact"
description: "Telegram type savedPhoneContact returning SavedContact."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "savedPhoneContact"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1142bd56"
---

## Signature

```tl
savedPhoneContact#1142bd56 phone:string first_name:string last_name:string date:int = SavedContact;
```

## Result type

`SavedContact`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone | string | — | — |  |
| first_name | string | — | — |  |
| last_name | string | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import SavedPhoneContact
```

Public access: `miniproto.raw.types.SavedPhoneContact`.

## Result family

[`SavedContact`](/reference/telegram/types/results/saved-contact/)

## Relationships

- Result family: [`SavedContact`](/reference/telegram/types/results/saved-contact/)
- Returned by: [`contacts.getSaved()`](/reference/telegram/functions/contacts/get-saved/)

[Schema sources](/reference/telegram/#provenance)
