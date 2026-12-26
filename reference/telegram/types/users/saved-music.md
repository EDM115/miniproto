# users.savedMusic

Source: https://edm115.github.io/miniproto/reference/telegram/types/users/saved-music/

## Signature

```tl
users.savedMusic#34a2f297 count:int documents:Vector<Document> = users.SavedMusic;
```

## Result type

`users.SavedMusic`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| documents | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import UsersSavedMusic
```

Public access: `miniproto.raw.types.UsersSavedMusic`.

## Result family

[`users.SavedMusic`](https://edm115.github.io/miniproto/reference/telegram/types/results/users-saved-music.md)

## Relationships

- Result family: [`users.SavedMusic`](https://edm115.github.io/miniproto/reference/telegram/types/results/users-saved-music.md)
- Related constructors: [`users.savedMusicNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/users/saved-music-not-modified.md)
- Returned by: [`users.getSavedMusic()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-saved-music.md), [`users.getSavedMusicByID()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-saved-music-by-id.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
