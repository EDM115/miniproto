# inputWebFileLocation

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-location/

## Signature

```tl
inputWebFileLocation#c239d686 url:string access_hash:long = InputWebFileLocation;
```

## Result type

`InputWebFileLocation`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputWebFileLocation
```

Public access: `miniproto.raw.types.InputWebFileLocation`.

## Result family

[`InputWebFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-web-file-location.md)

## Relationships

- Result family: [`InputWebFileLocation`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-web-file-location.md)
- Related constructors: [`inputWebFileAudioAlbumThumbLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-audio-album-thumb-location.md), [`inputWebFileGeoPointLocation`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-file-geo-point-location.md)
- Accepted by: [`upload.getWebFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-web-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
