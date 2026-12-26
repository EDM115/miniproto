# messages.savedGifs

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-gifs/

## Signature

```tl
messages.savedGifs#84a02a0d hash:long gifs:Vector<Document> = messages.SavedGifs;
```

## Result type

`messages.SavedGifs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| gifs | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSavedGifs
```

Public access: `miniproto.raw.types.MessagesSavedGifs`.

## Result family

[`messages.SavedGifs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-saved-gifs.md)

## Relationships

- Result family: [`messages.SavedGifs`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-saved-gifs.md)
- Related constructors: [`messages.savedGifsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-gifs-not-modified.md)
- Returned by: [`messages.getSavedGifs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-gifs.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
