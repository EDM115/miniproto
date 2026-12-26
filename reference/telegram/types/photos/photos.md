# photos.photos

Source: https://edm115.github.io/miniproto/reference/telegram/types/photos/photos/

## Signature

```tl
photos.photos#8dca6aa5 photos:Vector<Photo> users:Vector<User> = photos.Photos;
```

## Result type

`photos.Photos`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| photos | Vector<Photo> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhotosPhotos
```

Public access: `miniproto.raw.types.PhotosPhotos`.

## Result family

[`photos.Photos`](https://edm115.github.io/miniproto/reference/telegram/types/results/photos-photos.md)

## Relationships

- Result family: [`photos.Photos`](https://edm115.github.io/miniproto/reference/telegram/types/results/photos-photos.md)
- Related constructors: [`photos.photosSlice`](https://edm115.github.io/miniproto/reference/telegram/types/photos/photos-slice.md)
- Returned by: [`photos.getUserPhotos()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/get-user-photos.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
