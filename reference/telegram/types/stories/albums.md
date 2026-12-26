# stories.albums

Source: https://edm115.github.io/miniproto/reference/telegram/types/stories/albums/

## Signature

```tl
stories.albums#c3987a3a hash:long albums:Vector<StoryAlbum> = stories.Albums;
```

## Result type

`stories.Albums`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| albums | Vector<StoryAlbum> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StoriesAlbums
```

Public access: `miniproto.raw.types.StoriesAlbums`.

## Result family

[`stories.Albums`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-albums.md)

## Relationships

- Result family: [`stories.Albums`](https://edm115.github.io/miniproto/reference/telegram/types/results/stories-albums.md)
- Related constructors: [`stories.albumsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/stories/albums-not-modified.md)
- Returned by: [`stories.getAlbums()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/get-albums.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
