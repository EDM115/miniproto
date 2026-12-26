---
title: "upload.fileCdnRedirect"
description: "Telegram type upload.fileCdnRedirect returning upload.File."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "upload.fileCdnRedirect"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "upload"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf18cda44"
---

## Signature

```tl
upload.fileCdnRedirect#f18cda44 dc_id:int file_token:bytes encryption_key:bytes encryption_iv:bytes file_hashes:Vector<FileHash> = upload.File;
```

## Result type

`upload.File`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dc_id | int | — | — |  |
| file_token | bytes | — | — |  |
| encryption_key | bytes | — | — |  |
| encryption_iv | bytes | — | — |  |
| file_hashes | Vector<FileHash> | — | — |  |

## Python binding

```python
from miniproto.raw.types import UploadFileCdnRedirect
```

Public access: `miniproto.raw.types.UploadFileCdnRedirect`.

## Result family

[`upload.File`](/reference/telegram/types/results/upload-file/)

## Relationships

- Result family: [`upload.File`](/reference/telegram/types/results/upload-file/)
- Related constructors: [`upload.file`](/reference/telegram/types/upload/file/)
- Returned by: [`upload.getFile()`](/reference/telegram/functions/upload/get-file/)

[Schema sources](/reference/telegram/#provenance)
