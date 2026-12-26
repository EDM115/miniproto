# inputEncryptedFile

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file/

## Signature

```tl
inputEncryptedFile#5a17b5e5 id:long access_hash:long = InputEncryptedFile;
```

## Result type

`InputEncryptedFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputEncryptedFile
```

Public access: `miniproto.raw.types.InputEncryptedFile`.

## Result family

[`InputEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-encrypted-file.md)

## Relationships

- Result family: [`InputEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-encrypted-file.md)
- Related constructors: [`inputEncryptedFileBigUploaded`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-big-uploaded.md), [`inputEncryptedFileEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-empty.md), [`inputEncryptedFileUploaded`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-uploaded.md)
- Accepted by: [`messages.sendEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-file.md), [`messages.uploadEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-encrypted-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
