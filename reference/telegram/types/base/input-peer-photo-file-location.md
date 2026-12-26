# inputPeerPhotoFileLocation

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-peer-photo-file-location/

## Signature

```tl
inputPeerPhotoFileLocation#37257e99 flags:# big:flags.0?true peer:InputPeer photo_id:long = InputFileLocation;
```

## Result type

`InputFileLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| big | flags.0?true | flags.0 | — |  |
| peer | InputPeer | — | — |  |
| photo_id | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| big | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputPeerPhotoFileLocation
```

Public access: `miniproto.raw.types.InputPeerPhotoFileLocation`.

## Result family

[`InputFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-file-location.md)

## Relationships

- Result family: [`InputFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-file-location.md)
- Related constructors: [`inputDocumentFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-document-file-location.md), [`inputEncryptedFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-location.md), [`inputFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-file-location.md), [`inputGroupCallStream`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-group-call-stream.md), [`inputPeerPhotoFileLocationLegacy`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-peer-photo-file-location-legacy.md), [`inputPhotoFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-photo-file-location.md), [`inputPhotoLegacyFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-photo-legacy-file-location.md), [`inputSecureFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-secure-file-location.md), [`inputStickerSetThumb`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-thumb.md), [`inputStickerSetThumbLegacy`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sticker-set-thumb-legacy.md), [`inputTakeoutFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-takeout-file-location.md)
- Accepted by: [`upload.getFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file.md), [`upload.getFileHashes()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file-hashes.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
