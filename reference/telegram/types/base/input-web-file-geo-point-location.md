# inputWebFileGeoPointLocation

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-geo-point-location/

## Signature

```tl
inputWebFileGeoPointLocation#9f2221c9 geo_point:InputGeoPoint access_hash:long w:int h:int zoom:int scale:int = InputWebFileLocation;
```

## Result type

`InputWebFileLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| geo_point | InputGeoPoint | — | — |  |
| access_hash | long | — | — |  |
| w | int | — | — |  |
| h | int | — | — |  |
| zoom | int | — | — |  |
| scale | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputWebFileGeoPointLocation
```

Public access: `miniproto.raw.types.InputWebFileGeoPointLocation`.

## Result family

[`InputWebFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-web-file-location.md)

## Relationships

- Result family: [`InputWebFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-web-file-location.md)
- Related constructors: [`inputWebFileAudioAlbumThumbLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-audio-album-thumb-location.md), [`inputWebFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-location.md)
- Accepted by: [`upload.getWebFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-web-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
