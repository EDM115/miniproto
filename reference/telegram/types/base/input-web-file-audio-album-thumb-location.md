# inputWebFileAudioAlbumThumbLocation

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-audio-album-thumb-location/

## Signature

```tl
inputWebFileAudioAlbumThumbLocation#f46fe924 flags:# small:flags.2?true document:flags.0?InputDocument title:flags.1?string performer:flags.1?string = InputWebFileLocation;
```

## Result type

`InputWebFileLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| small | flags.2?true | flags.2 | — |  |
| document | flags.0?InputDocument | flags.0 | — |  |
| title | flags.1?string | flags.1 | — |  |
| performer | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| small | 2 | Controlled by `flags`; present when this bit is set. |
| document | 0 | Controlled by `flags`; present when this bit is set. |
| title | 1 | Controlled by `flags`; present when this bit is set. |
| performer | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputWebFileAudioAlbumThumbLocation
```

Public access: `miniproto.raw.types.InputWebFileAudioAlbumThumbLocation`.

## Result family

[`InputWebFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-web-file-location.md)

## Relationships

- Result family: [`InputWebFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-web-file-location.md)
- Related constructors: [`inputWebFileGeoPointLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-geo-point-location.md), [`inputWebFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-location.md)
- Accepted by: [`upload.getWebFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-web-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
