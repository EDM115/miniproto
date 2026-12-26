---
title: "upload.webFile"
description: "Telegram type upload.webFile returning upload.WebFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "upload.webFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "upload"
layer: 238
schema_source: "tdlib"
constructor_id: "0x21e753bc"
---

## Signature

```tl
upload.webFile#21e753bc size:int mime_type:string file_type:storage.FileType mtime:int bytes:bytes = upload.WebFile;
```

## Result type

`upload.WebFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| size | int | — | — |  |
| mime_type | string | — | — |  |
| file_type | storage.FileType | — | — |  |
| mtime | int | — | — |  |
| bytes | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import UploadWebFile
```

Public access: `miniproto.raw.types.UploadWebFile`.

## Result family

[`upload.WebFile`](/reference/telegram/types/results/upload-web-file/)

## Relationships

- Result family: [`upload.WebFile`](/reference/telegram/types/results/upload-web-file/)
- Returned by: [`upload.getWebFile()`](/reference/telegram/functions/upload/get-web-file/)

[Schema sources](/reference/telegram/#provenance)
