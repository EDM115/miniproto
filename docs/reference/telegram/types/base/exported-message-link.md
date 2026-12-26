---
title: "exportedMessageLink"
description: "Telegram type exportedMessageLink returning ExportedMessageLink."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "exportedMessageLink"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5dab1af4"
---

## Signature

```tl
exportedMessageLink#5dab1af4 link:string html:string = ExportedMessageLink;
```

## Result type

`ExportedMessageLink`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| link | string | — | — |  |
| html | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import ExportedMessageLink
```

Public access: `miniproto.raw.types.ExportedMessageLink`.

## Result family

[`ExportedMessageLink`](/reference/telegram/types/results/exported-message-link/)

## Relationships

- Result family: [`ExportedMessageLink`](/reference/telegram/types/results/exported-message-link/)
- Returned by: [`channels.exportMessageLink()`](/reference/telegram/functions/channels/export-message-link/)

[Schema sources](/reference/telegram/#provenance)
