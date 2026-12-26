---
title: "inputPhoneContact"
description: "Telegram type inputPhoneContact returning InputContact."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPhoneContact"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6a1dc4be"
---

## Signature

```tl
inputPhoneContact#6a1dc4be flags:# client_id:long phone:string first_name:string last_name:string note:flags.0?TextWithEntities = InputContact;
```

## Result type

`InputContact`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| client_id | long | — | — |  |
| phone | string | — | — |  |
| first_name | string | — | — |  |
| last_name | string | — | — |  |
| note | flags.0?TextWithEntities | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| note | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputPhoneContact
```

Public access: `miniproto.raw.types.InputPhoneContact`.

## Result family

[`InputContact`](/reference/telegram/types/results/input-contact/)

## Relationships

- Result family: [`InputContact`](/reference/telegram/types/results/input-contact/)
- Accepted by: [`contacts.importContacts()`](/reference/telegram/functions/contacts/import-contacts/)

[Schema sources](/reference/telegram/#provenance)
