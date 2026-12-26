# upload.cdnFileReuploadNeeded

Source: https://edm115.github.io/miniproto/reference/telegram/types/upload/cdn-file-reupload-needed/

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

[`upload.CdnFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-cdn-file.md)

## Relationships

- Result family: [`upload.CdnFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-cdn-file.md)
- Related constructors: [`upload.cdnFile`](https://edm115.github.io/miniproto/reference/telegram/types/upload/cdn-file.md)
- Returned by: [`upload.getCdnFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-cdn-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
