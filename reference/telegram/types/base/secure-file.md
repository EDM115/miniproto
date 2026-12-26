# secureFile

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/secure-file/

## Signature

```tl
secureFile#7d09c27e id:long access_hash:long size:long dc_id:int date:int file_hash:bytes secret:bytes = SecureFile;
```

## Result type

`SecureFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| size | long | — | — |  |
| dc_id | int | — | — |  |
| date | int | — | — |  |
| file_hash | bytes | — | — |  |
| secret | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureFile
```

Public access: `miniproto.raw.types.SecureFile`.

## Result family

[`SecureFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-file.md)

## Relationships

- Result family: [`SecureFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-file.md)
- Related constructors: [`secureFileEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-file-empty.md)
- Accepted by: [`secureValue`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
