# upload.file

Source: https://edm115.github.io/miniproto/reference/telegram/types/upload/file/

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

[`upload.File`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-file.md)

## Relationships

- Result family: [`upload.File`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-file.md)
- Related constructors: [`upload.fileCdnRedirect`](https://edm115.github.io/miniproto/reference/telegram/types/upload/file-cdn-redirect.md)
- Returned by: [`upload.getFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
