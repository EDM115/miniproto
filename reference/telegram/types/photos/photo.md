# photos.photo

Source: https://edm115.github.io/miniproto/reference/telegram/types/photos/photo/

## Signature

```tl
photos.photo#20212ca8 photo:Photo users:Vector<User> = photos.Photo;
```

## Result type

`photos.Photo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| photo | Photo | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhotosPhoto
```

Public access: `miniproto.raw.types.PhotosPhoto`.

## Result family

[`photos.Photo`](https://edm115.github.io/miniproto/reference/telegram/types/results/photos-photo.md)

## Relationships

- Result family: [`photos.Photo`](https://edm115.github.io/miniproto/reference/telegram/types/results/photos-photo.md)
- Returned by: [`photos.updateProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/update-profile-photo.md), [`photos.uploadContactProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-contact-profile-photo.md), [`photos.uploadProfilePhoto()`](https://edm115.github.io/miniproto/reference/telegram/functions/photos/upload-profile-photo.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
