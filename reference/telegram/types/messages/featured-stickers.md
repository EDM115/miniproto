# messages.featuredStickers

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/featured-stickers/

## Signature

```tl
messages.featuredStickers#be382906 flags:# premium:flags.0?true hash:long count:int sets:Vector<StickerSetCovered> unread:Vector<long> = messages.FeaturedStickers;
```

## Result type

`messages.FeaturedStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| premium | flags.0?true | flags.0 | — |  |
| hash | long | — | — |  |
| count | int | — | — |  |
| sets | Vector<StickerSetCovered> | — | — |  |
| unread | Vector<long> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| premium | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesFeaturedStickers
```

Public access: `miniproto.raw.types.MessagesFeaturedStickers`.

## Result family

[`messages.FeaturedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-featured-stickers.md)

## Relationships

- Result family: [`messages.FeaturedStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-featured-stickers.md)
- Related constructors: [`messages.featuredStickersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/featured-stickers-not-modified.md)
- Returned by: [`messages.getFeaturedEmojiStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-featured-emoji-stickers.md), [`messages.getFeaturedStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-featured-stickers.md), [`messages.getOldFeaturedStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-old-featured-stickers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
