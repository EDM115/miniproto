# messages.allStickers

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/all-stickers/

## Signature

```tl
messages.allStickers#cdbbcebb hash:long sets:Vector<StickerSet> = messages.AllStickers;
```

## Result type

`messages.AllStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| sets | Vector<StickerSet> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesAllStickers
```

Public access: `miniproto.raw.types.MessagesAllStickers`.

## Result family

[`messages.AllStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-all-stickers.md)

## Relationships

- Result family: [`messages.AllStickers`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-all-stickers.md)
- Related constructors: [`messages.allStickersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/all-stickers-not-modified.md)
- Returned by: [`messages.getAllStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-all-stickers.md), [`messages.getEmojiStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-emoji-stickers.md), [`messages.getMaskStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-mask-stickers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
