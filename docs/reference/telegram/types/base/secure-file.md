---
title: "secureFile"
description: "Telegram type secureFile returning SecureFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "secureFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x7d09c27e"
---

## Signature

```tl
secureFile#7d09c27e id:long access_hash:long size:long dc_id:int date:int file_hash:bytes secret:bytes = SecureFile;
```

## Result type

`SecureFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| size | long | — | — |  |
| dc_id | int | — | — |  |
| date | int | — | — |  |
| file_hash | bytes | — | — |  |
| secret | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureFile
```

Public access: `miniproto.raw.types.SecureFile`.

## Result family

[`SecureFile`](/reference/telegram/types/results/secure-file/)

## Relationships

- Result family: [`SecureFile`](/reference/telegram/types/results/secure-file/)
- Related constructors: [`secureFileEmpty`](/reference/telegram/types/base/secure-file-empty/)
- Accepted by: [`secureValue`](/reference/telegram/types/base/secure-value/)

[Schema sources](/reference/telegram/#provenance)
