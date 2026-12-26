---
title: "auth.exportedAuthorization"
description: "Telegram type auth.exportedAuthorization returning auth.ExportedAuthorization."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.exportedAuthorization"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb434e2b8"
---

## Signature

```tl
auth.exportedAuthorization#b434e2b8 id:long bytes:bytes = auth.ExportedAuthorization;
```

## Result type

`auth.ExportedAuthorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| bytes | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthExportedAuthorization
```

Public access: `miniproto.raw.types.AuthExportedAuthorization`.

## Result family

[`auth.ExportedAuthorization`](/reference/telegram/types/results/auth-exported-authorization/)

## Relationships

- Result family: [`auth.ExportedAuthorization`](/reference/telegram/types/results/auth-exported-authorization/)
- Returned by: [`auth.exportAuthorization()`](/reference/telegram/functions/auth/export-authorization/)

[Schema sources](/reference/telegram/#provenance)
