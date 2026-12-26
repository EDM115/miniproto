# encryptedFile

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-file/

## Signature

```tl
encryptedFile#a8008cd8 id:long access_hash:long size:long dc_id:int key_fingerprint:int = EncryptedFile;
```

## Result type

`EncryptedFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| size | long | — | — |  |
| dc_id | int | — | — |  |
| key_fingerprint | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import EncryptedFile
```

Public access: `miniproto.raw.types.EncryptedFile`.

## Result family

[`EncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-file.md)

## Relationships

- Result family: [`EncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-file.md)
- Related constructors: [`encryptedFileEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-file-empty.md)
- Accepted by: [`encryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-message.md), [`messages.sentEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sent-encrypted-file.md)
- Returned by: [`messages.uploadEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-encrypted-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
