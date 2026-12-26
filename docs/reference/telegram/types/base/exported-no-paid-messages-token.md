---
title: "exportedNoPaidMessagesToken"
description: "Telegram type exportedNoPaidMessagesToken returning ExportedNoPaidMessagesToken."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "exportedNoPaidMessagesToken"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x695dd042"
---

## Signature

```tl
exportedNoPaidMessagesToken#695dd042 flags:# token:string url:string expires:flags.0?int = ExportedNoPaidMessagesToken;
```

## Result type

`ExportedNoPaidMessagesToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| token | string | — | — |  |
| url | string | — | — |  |
| expires | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| expires | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ExportedNoPaidMessagesToken
```

Public access: `miniproto.raw.types.ExportedNoPaidMessagesToken`.

## Result family

[`ExportedNoPaidMessagesToken`](/reference/telegram/types/results/exported-no-paid-messages-token/)

## Relationships

- Result family: [`ExportedNoPaidMessagesToken`](/reference/telegram/types/results/exported-no-paid-messages-token/)
- Returned by: [`contacts.exportNoPaidMessagesToken()`](/reference/telegram/functions/contacts/export-no-paid-messages-token/)

[Schema sources](/reference/telegram/#provenance)
