---
title: "upload.file"
description: "Telegram type upload.file returning upload.File."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "upload.file"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "upload"
layer: 238
schema_source: "tdlib"
constructor_id: "0x096a18d5"
---

## Signature

```tl
upload.file#096a18d5 type:storage.FileType mtime:int bytes:bytes = upload.File;
```

## Result type

`upload.File`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| type | storage.FileType | — | — |  |
| mtime | int | — | — |  |
| bytes | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import UploadFile
```

Public access: `miniproto.raw.types.UploadFile`.

## Result family

[`upload.File`](/reference/telegram/types/results/upload-file/)

## Relationships

- Result family: [`upload.File`](/reference/telegram/types/results/upload-file/)
- Related constructors: [`upload.fileCdnRedirect`](/reference/telegram/types/upload/file-cdn-redirect/)
- Returned by: [`upload.getFile()`](/reference/telegram/functions/upload/get-file/)

[Schema sources](/reference/telegram/#provenance)
