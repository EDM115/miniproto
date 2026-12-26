# storyAlbum

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/story-album/

## Signature

```tl
storyAlbum#9325705a flags:# album_id:int title:string icon_photo:flags.0?Photo icon_video:flags.1?Document = StoryAlbum;
```

## Result type

`StoryAlbum`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| album_id | int | — | — |  |
| title | string | — | — |  |
| icon_photo | flags.0?Photo | flags.0 | — |  |
| icon_video | flags.1?Document | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| icon_photo | 0 | Controlled by `flags`; present when this bit is set. |
| icon_video | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryAlbum
```

Public access: `miniproto.raw.types.StoryAlbum`.

## Result family

[`StoryAlbum`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-album.md)

## Relationships

- Result family: [`StoryAlbum`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-album.md)
- Accepted by: [`stories.albums`](https://edm115.github.io/miniproto/reference/telegram/types/stories/albums.md)
- Returned by: [`stories.createAlbum()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/create-album.md), [`stories.updateAlbum()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/update-album.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
