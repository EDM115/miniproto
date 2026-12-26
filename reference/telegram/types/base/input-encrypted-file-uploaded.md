# inputEncryptedFileUploaded

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-uploaded/

## Signature

```tl
inputEncryptedFileUploaded#64bd0306 id:long parts:int md5_checksum:string key_fingerprint:int = InputEncryptedFile;
```

## Result type

`InputEncryptedFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| parts | int | — | — |  |
| md5_checksum | string | — | — |  |
| key_fingerprint | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputEncryptedFileUploaded
```

Public access: `miniproto.raw.types.InputEncryptedFileUploaded`.

## Result family

[`InputEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-encrypted-file.md)

## Relationships

- Result family: [`InputEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-encrypted-file.md)
- Related constructors: [`inputEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file.md), [`inputEncryptedFileBigUploaded`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-big-uploaded.md), [`inputEncryptedFileEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-empty.md)
- Accepted by: [`messages.sendEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-file.md), [`messages.uploadEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-encrypted-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
