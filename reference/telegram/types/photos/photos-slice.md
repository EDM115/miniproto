# photos.photosSlice

Source: https://edm115.github.io/miniproto/reference/telegram/types/photos/photos-slice/

## Signature

```tl
photos.photosSlice#15051f54 count:int photos:Vector<Photo> users:Vector<User> = photos.Photos;
```

## Result type

`photos.Photos`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| photos | Vector<Photo> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhotosPhotosSlice
```

Public access: `miniproto.raw.types.PhotosPhotosSlice`.

## Result family

[`photos.Photos`](https://edm115.github.io/miniproto/reference/telegram/types/results/photos-photos.md)

## Relationships

- Result family: [`photos.Photos`](https://edm115.github.io/miniproto/reference/telegram/types/results/photos-photos.md)
- Related constructors: [`photos.photos`](https://edm115.github.io/miniproto/reference/telegram/types/photos/photos.md)
- Returned by: [`photos.getUserPhotos()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/get-user-photos.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
