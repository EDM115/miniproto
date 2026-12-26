# messages.foundStickerSets

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/found-sticker-sets/

## Signature

```tl
messages.foundStickerSets#8af09dd2 hash:long sets:Vector<StickerSetCovered> = messages.FoundStickerSets;
```

## Result type

`messages.FoundStickerSets`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| sets | Vector<StickerSetCovered> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesFoundStickerSets
```

Public access: `miniproto.raw.types.MessagesFoundStickerSets`.

## Result family

[`messages.FoundStickerSets`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-found-sticker-sets.md)

## Relationships

- Result family: [`messages.FoundStickerSets`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-found-sticker-sets.md)
- Related constructors: [`messages.foundStickerSetsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/found-sticker-sets-not-modified.md)
- Returned by: [`messages.searchEmojiStickerSets()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-emoji-sticker-sets.md), [`messages.searchStickerSets()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-sticker-sets.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
