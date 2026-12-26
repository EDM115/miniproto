---
title: "messages.stickerSet"
description: "Telegram type messages.stickerSet returning messages.StickerSet."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.stickerSet"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6e153f16"
---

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

[`messages.StickerSet`](/reference/telegram/types/results/messages-sticker-set/)

## Relationships

- Result family: [`messages.StickerSet`](/reference/telegram/types/results/messages-sticker-set/)
- Related constructors: [`messages.stickerSetNotModified`](/reference/telegram/types/messages/sticker-set-not-modified/)
- Accepted by: [`updateNewStickerSet`](/reference/telegram/types/base/update-new-sticker-set/)
- Returned by: [`messages.getStickerSet()`](/reference/telegram/functions/messages/get-sticker-set/), [`stickers.addStickerToSet()`](/reference/telegram/functions/stickers/add-sticker-to-set/), [`stickers.changeSticker()`](/reference/telegram/functions/stickers/change-sticker/), [`stickers.changeStickerPosition()`](/reference/telegram/functions/stickers/change-sticker-position/), [`stickers.createStickerSet()`](/reference/telegram/functions/stickers/create-sticker-set/), [`stickers.removeStickerFromSet()`](/reference/telegram/functions/stickers/remove-sticker-from-set/), [`stickers.renameStickerSet()`](/reference/telegram/functions/stickers/rename-sticker-set/), [`stickers.replaceSticker()`](/reference/telegram/functions/stickers/replace-sticker/), [`stickers.setStickerSetThumb()`](/reference/telegram/functions/stickers/set-sticker-set-thumb/)

[Schema sources](/reference/telegram/#provenance)
