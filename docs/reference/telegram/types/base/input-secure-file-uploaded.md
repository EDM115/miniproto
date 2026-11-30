---
title: "inputSecureFileUploaded"
description: "Telegram type inputSecureFileUploaded returning InputSecureFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputSecureFileUploaded"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x3334b0f0"
---

## Signature

```tl
inputSecureFileUploaded#3334b0f0 id:long parts:int md5_checksum:string file_hash:bytes secret:bytes = InputSecureFile;
```

## Result type

`InputSecureFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| parts | int | — | — |  |
| md5_checksum | string | — | — |  |
| file_hash | bytes | — | — |  |
| secret | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputSecureFileUploaded
```

Public access: `miniproto.raw.types.InputSecureFileUploaded`.

## Result family

[`InputSecureFile`](/reference/telegram/types/results/input-secure-file/)

## Relationships

- Result family: [`InputSecureFile`](/reference/telegram/types/results/input-secure-file/)
- Related constructors: [`inputSecureFile`](/reference/telegram/types/base/input-secure-file/)
- Accepted by: [`inputSecureValue`](/reference/telegram/types/base/input-secure-value/)

[Schema sources](/reference/telegram/#provenance)
