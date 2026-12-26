# upload.getFile()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file/

## Signature

```tl
upload.getFile#be5335be flags:# precise:flags.0?true cdn_supported:flags.1?true location:InputFileLocation offset:long limit:int = upload.File;
```

## Result type

`upload.File`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| precise | flags.0?true | flags.0 | — |  |
| cdn_supported | flags.1?true | flags.1 | — |  |
| location | InputFileLocation | — | — |  |
| offset | long | — | — |  |
| limit | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| precise | 0 | Controlled by `flags`; present when this bit is set. |
| cdn_supported | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import UploadGetFile
```

Public access: `miniproto.raw.functions.UploadGetFile`.

## Result family

[`upload.File`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-file.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CDN_METHOD_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/cdn-method-invalid.md) | You can't call this method in a CDN DC. |
| 400 | [`CHANNEL_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-invalid.md) | The provided channel is invalid. |
| 400 | [`CHANNEL_PRIVATE`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-private.md) | You haven't joined this channel/supergroup. |
| 400 | [`FILE_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/file-id-invalid.md) | The provided file id is invalid. |
| 400 | [`FILE_REFERENCE_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/file-reference-empty-400.md) | An empty [file reference](https://core.telegram.org/api/file-references) was specified. |
| 400 | [`FILE_REFERENCE_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/file-reference-expired-400.md) | File reference expired, it must be refetched as described in [the documentation](https://core.telegram.org/api/file-references). |
| 400 | [`FILE_REFERENCE_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/file-reference-invalid-400.md) | The specified [file reference](https://core.telegram.org/api/file-references) is invalid. |
| 400 | [`LIMIT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/limit-invalid.md) | The provided limit is invalid. |
| 400 | [`LOCATION_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/location-invalid.md) | The provided location is invalid. |
| 400 | [`MSG_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/msg-id-invalid.md) | Invalid message ID provided. |
| 400 | [`OFFSET_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/offset-invalid.md) | The provided offset is invalid. |
| 400 | [`PEER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/peer-id-invalid.md) | The provided peer id is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 406 | [`FILEREF_UPGRADE_NEEDED`](https://edm115.github.io/miniproto/reference/telegram/errors/fileref-upgrade-needed.md) | The client has to be updated in order to support [file references](https://core.telegram.org/api/file-references). |
| 420 | [`FLOOD_PREMIUM_WAIT_%d`](https://edm115.github.io/miniproto/reference/telegram/errors/flood-premium-wait.md) | Please wait %d seconds before repeating the action, or purchase a [Telegram Premium subscription](https://core.telegram.org/api/premium) to remove this rate limit. |

## Accepted types

[`InputFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-file-location.md)
Known selected constructors: [`inputDocumentFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-document-file-location.md), [`inputEncryptedFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-location.md), [`inputFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-location.md), [`inputGroupCallStream`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-group-call-stream.md), [`inputPeerPhotoFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-peer-photo-file-location.md), [`inputPeerPhotoFileLocationLegacy`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-peer-photo-file-location-legacy.md), [`inputPhotoFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-photo-file-location.md), [`inputPhotoLegacyFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-photo-legacy-file-location.md), [`inputSecureFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-secure-file-location.md), [`inputStickerSetThumb`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-thumb.md), [`inputStickerSetThumbLegacy`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-thumb-legacy.md), [`inputTakeoutFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-takeout-file-location.md)

## Returned types

[`upload.File`](https://edm115.github.io/miniproto/reference/telegram/types/results/upload-file.md)
Known selected constructors: [`upload.file`](https://edm115.github.io/miniproto/reference/telegram/types/upload/file.md), [`upload.fileCdnRedirect`](https://edm115.github.io/miniproto/reference/telegram/types/upload/file-cdn-redirect.md)

## Related methods

[`upload.getFileHashes()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file-hashes.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
