---
title: "upload.cdnFile"
description: "Telegram type upload.cdnFile returning upload.CdnFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "upload.cdnFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "upload"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa99fca4f"
---

## Signature

```tl
upload.cdnFile#a99fca4f bytes:bytes = upload.CdnFile;
```

## Result type

`upload.CdnFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bytes | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import UploadCdnFile
```

Public access: `miniproto.raw.types.UploadCdnFile`.

## Result family

[`upload.CdnFile`](/reference/telegram/types/results/upload-cdn-file/)

## Relationships

- Result family: [`upload.CdnFile`](/reference/telegram/types/results/upload-cdn-file/)
- Related constructors: [`upload.cdnFileReuploadNeeded`](/reference/telegram/types/upload/cdn-file-reupload-needed/)
- Returned by: [`upload.getCdnFile()`](/reference/telegram/functions/upload/get-cdn-file/)

[Schema sources](/reference/telegram/#provenance)
