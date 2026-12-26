# upload.webFile

Source: https://edm115.github.io/miniproto/reference/telegram/types/upload/web-file/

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

[`upload.WebFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-web-file.md)

## Relationships

- Result family: [`upload.WebFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-web-file.md)
- Returned by: [`upload.getWebFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-web-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
