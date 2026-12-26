# inputEncryptedFileBigUploaded

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-big-uploaded/

## Signature

```tl
inputEncryptedFileBigUploaded#2dc173c8 id:long parts:int key_fingerprint:int = InputEncryptedFile;
```

## Result type

`InputEncryptedFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| parts | int | — | — |  |
| key_fingerprint | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputEncryptedFileBigUploaded
```

Public access: `miniproto.raw.types.InputEncryptedFileBigUploaded`.

## Result family

[`InputEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-encrypted-file.md)

## Relationships

- Result family: [`InputEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-encrypted-file.md)
- Related constructors: [`inputEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file.md), [`inputEncryptedFileEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-empty.md), [`inputEncryptedFileUploaded`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-uploaded.md)
- Accepted by: [`messages.sendEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-file.md), [`messages.uploadEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-encrypted-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
