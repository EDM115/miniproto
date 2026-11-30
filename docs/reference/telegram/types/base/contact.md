---
title: "contact"
description: "Telegram type contact returning Contact."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contact"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x145ade0b"
---

## Signature

```tl
contact#145ade0b user_id:long mutual:Bool = Contact;
```

## Result type

`Contact`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| user_id | long | — | — |  |
| mutual | Bool | — | — |  |

## Python binding

```python
from miniproto.raw.types import Contact
```

Public access: `miniproto.raw.types.Contact`.

## Result family

[`Contact`](/reference/telegram/types/results/contact/)

## Relationships

- Result family: [`Contact`](/reference/telegram/types/results/contact/)
- Accepted by: [`contacts.contacts`](/reference/telegram/types/contacts/contacts/)

[Schema sources](/reference/telegram/#provenance)
