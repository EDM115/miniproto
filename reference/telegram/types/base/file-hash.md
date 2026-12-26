# fileHash

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/file-hash/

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

[`FileHash`](https://edm115.github.io/miniproto/reference/telegram/types/results/file-hash.md)

## Relationships

- Result family: [`FileHash`](https://edm115.github.io/miniproto/reference/telegram/types/results/file-hash.md)
- Accepted by: [`upload.fileCdnRedirect`](https://edm115.github.io/miniproto/reference/telegram/types/upload/file-cdn-redirect.md)
- Returned by: [`upload.getCdnFileHashes()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-cdn-file-hashes.md), [`upload.getFileHashes()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file-hashes.md), [`upload.reuploadCdnFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/reupload-cdn-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
