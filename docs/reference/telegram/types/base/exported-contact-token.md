---
title: "exportedContactToken"
description: "Telegram type exportedContactToken returning ExportedContactToken."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "exportedContactToken"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x41bf109b"
---

## Signature

```tl
exportedContactToken#41bf109b url:string expires:int = ExportedContactToken;
```

## Result type

`ExportedContactToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| expires | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ExportedContactToken
```

Public access: `miniproto.raw.types.ExportedContactToken`.

## Result family

[`ExportedContactToken`](/reference/telegram/types/results/exported-contact-token/)

## Relationships

- Result family: [`ExportedContactToken`](/reference/telegram/types/results/exported-contact-token/)
- Returned by: [`contacts.exportContactToken()`](/reference/telegram/functions/contacts/export-contact-token/)

[Schema sources](/reference/telegram/#provenance)
