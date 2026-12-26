---
title: "fileHash"
description: "Telegram type fileHash returning FileHash."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "fileHash"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf39b035c"
---

## Signature

```tl
fileHash#f39b035c offset:long limit:int hash:bytes = FileHash;
```

## Result type

`FileHash`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offset | long | — | — |  |
| limit | int | — | — |  |
| hash | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import FileHash
```

Public access: `miniproto.raw.types.FileHash`.

## Result family

[`FileHash`](/reference/telegram/types/results/file-hash/)

## Relationships

- Result family: [`FileHash`](/reference/telegram/types/results/file-hash/)
- Accepted by: [`upload.fileCdnRedirect`](/reference/telegram/types/upload/file-cdn-redirect/)
- Returned by: [`upload.getCdnFileHashes()`](/reference/telegram/functions/upload/get-cdn-file-hashes/), [`upload.getFileHashes()`](/reference/telegram/functions/upload/get-file-hashes/), [`upload.reuploadCdnFile()`](/reference/telegram/functions/upload/reupload-cdn-file/)

[Schema sources](/reference/telegram/#provenance)
