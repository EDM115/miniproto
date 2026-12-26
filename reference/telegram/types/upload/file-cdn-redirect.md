# upload.fileCdnRedirect

Source: https://edm115.github.io/miniproto/reference/telegram/types/upload/file-cdn-redirect/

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

[`upload.File`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-file.md)

## Relationships

- Result family: [`upload.File`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-file.md)
- Related constructors: [`upload.file`](https://edm115.github.io/miniproto/reference/telegram/types/upload/file.md)
- Returned by: [`upload.getFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
