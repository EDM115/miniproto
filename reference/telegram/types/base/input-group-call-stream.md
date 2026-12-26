# inputGroupCallStream

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-group-call-stream/

## Signature

```tl
inputGroupCallStream#0598a92a flags:# call:InputGroupCall time_ms:long scale:int video_channel:flags.0?int video_quality:flags.0?int = InputFileLocation;
```

## Result type

`InputFileLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| call | InputGroupCall | — | — |  |
| time_ms | long | — | — |  |
| scale | int | — | — |  |
| video_channel | flags.0?int | flags.0 | — |  |
| video_quality | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| video_channel | 0 | Controlled by `flags`; present when this bit is set. |
| video_quality | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputGroupCallStream
```

Public access: `miniproto.raw.types.InputGroupCallStream`.

## Result family

[`InputFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-file-location.md)

## Relationships

- Result family: [`InputFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-file-location.md)
- Related constructors: [`inputDocumentFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-document-file-location.md), [`inputEncryptedFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-location.md), [`inputFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-location.md), [`inputPeerPhotoFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-peer-photo-file-location.md), [`inputPeerPhotoFileLocationLegacy`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-peer-photo-file-location-legacy.md), [`inputPhotoFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-photo-file-location.md), [`inputPhotoLegacyFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-photo-legacy-file-location.md), [`inputSecureFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-secure-file-location.md), [`inputStickerSetThumb`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-thumb.md), [`inputStickerSetThumbLegacy`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-thumb-legacy.md), [`inputTakeoutFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-takeout-file-location.md)
- Accepted by: [`upload.getFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file.md), [`upload.getFileHashes()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file-hashes.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
