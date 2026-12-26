# messages.stickerSet

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set/

## Signature

```tl
messages.stickerSet#6e153f16 set:StickerSet packs:Vector<StickerPack> keywords:Vector<StickerKeyword> documents:Vector<Document> = messages.StickerSet;
```

## Result type

`messages.StickerSet`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| set | StickerSet | — | — |  |
| packs | Vector<StickerPack> | — | — |  |
| keywords | Vector<StickerKeyword> | — | — |  |
| documents | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesStickerSet
```

Public access: `miniproto.raw.types.MessagesStickerSet`.

## Result family

[`messages.StickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sticker-set.md)

## Relationships

- Result family: [`messages.StickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sticker-set.md)
- Related constructors: [`messages.stickerSetNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set-not-modified.md)
- Accepted by: [`updateNewStickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-new-sticker-set.md)
- Returned by: [`messages.getStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-sticker-set.md), [`stickers.addStickerToSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/add-sticker-to-set.md), [`stickers.changeSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/change-sticker.md), [`stickers.changeStickerPosition()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/change-sticker-position.md), [`stickers.createStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/create-sticker-set.md), [`stickers.removeStickerFromSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/remove-sticker-from-set.md), [`stickers.renameStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/rename-sticker-set.md), [`stickers.replaceSticker()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/replace-sticker.md), [`stickers.setStickerSetThumb()`](https://edm115.github.io/miniproto/reference/telegram/functions/stickers/set-sticker-set-thumb.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
