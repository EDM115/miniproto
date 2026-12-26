---
title: "upload.cdnFileReuploadNeeded"
description: "Telegram type upload.cdnFileReuploadNeeded returning upload.CdnFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "upload.cdnFileReuploadNeeded"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "upload"
layer: 238
schema_source: "tdlib"
constructor_id: "0xeea8e46e"
---

## Signature

```tl
upload.cdnFileReuploadNeeded#eea8e46e request_token:bytes = upload.CdnFile;
```

## Result type

`upload.CdnFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| request_token | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import UploadCdnFileReuploadNeeded
```

Public access: `miniproto.raw.types.UploadCdnFileReuploadNeeded`.

## Result family

[`upload.CdnFile`](/reference/telegram/types/results/upload-cdn-file/)

## Relationships

- Result family: [`upload.CdnFile`](/reference/telegram/types/results/upload-cdn-file/)
- Related constructors: [`upload.cdnFile`](/reference/telegram/types/upload/cdn-file/)
- Returned by: [`upload.getCdnFile()`](/reference/telegram/functions/upload/get-cdn-file/)

[Schema sources](/reference/telegram/#provenance)
