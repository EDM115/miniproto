# upload.getFileHashes()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file-hashes/

## Signature

```tl
upload.getFileHashes#9156982a location:InputFileLocation offset:long = Vector<FileHash>;
```

## Result type

`Vector<FileHash>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| location | InputFileLocation | — | — |  |
| offset | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import UploadGetFileHashes
```

Public access: `miniproto.raw.functions.UploadGetFileHashes`.

## Result family

[`FileHash`](https://edm115.github.io/miniproto/reference/telegram/types/results/file-hash.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`LOCATION_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/location-invalid.md) | The provided location is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-file-location.md)
Known selected constructors: [`inputDocumentFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-document-file-location.md), [`inputEncryptedFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-location.md), [`inputFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-location.md), [`inputGroupCallStream`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-group-call-stream.md), [`inputPeerPhotoFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-peer-photo-file-location.md), [`inputPeerPhotoFileLocationLegacy`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-peer-photo-file-location-legacy.md), [`inputPhotoFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-photo-file-location.md), [`inputPhotoLegacyFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-photo-legacy-file-location.md), [`inputSecureFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-secure-file-location.md), [`inputStickerSetThumb`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-thumb.md), [`inputStickerSetThumbLegacy`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-thumb-legacy.md), [`inputTakeoutFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-takeout-file-location.md)

## Returned types

[`FileHash`](https://edm115.github.io/miniproto/reference/telegram/types/results/file-hash.md)
Known selected constructors: [`fileHash`](https://edm115.github.io/miniproto/reference/telegram/types/base/file-hash.md)

## Related methods

[`upload.getCdnFileHashes()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-cdn-file-hashes.md), [`upload.getFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file.md), [`upload.reuploadCdnFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/reupload-cdn-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
