# inputSecureFileUploaded

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-secure-file-uploaded/

## Signature

```tl
inputSecureFileUploaded#3334b0f0 id:long parts:int md5_checksum:string file_hash:bytes secret:bytes = InputSecureFile;
```

## Result type

`InputSecureFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| parts | int | — | — |  |
| md5_checksum | string | — | — |  |
| file_hash | bytes | — | — |  |
| secret | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputSecureFileUploaded
```

Public access: `miniproto.raw.types.InputSecureFileUploaded`.

## Result family

[`InputSecureFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-secure-file.md)

## Relationships

- Result family: [`InputSecureFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-secure-file.md)
- Related constructors: [`inputSecureFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-secure-file.md)
- Accepted by: [`inputSecureValue`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-secure-value.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
