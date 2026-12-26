---
title: "contactStatus"
description: "Telegram type contactStatus returning ContactStatus."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "contactStatus"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x16d9703b"
---

## Signature

```tl
contactStatus#16d9703b user_id:long status:UserStatus = ContactStatus;
```

## Result type

`ContactStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| user_id | long | — | — |  |
| status | UserStatus | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactStatus
```

Public access: `miniproto.raw.types.ContactStatus`.

## Result family

[`ContactStatus`](/reference/telegram/types/results/contact-status/)

## Relationships

- Result family: [`ContactStatus`](/reference/telegram/types/results/contact-status/)
- Returned by: [`contacts.getStatuses()`](/reference/telegram/functions/contacts/get-statuses/)

[Schema sources](/reference/telegram/#provenance)
