---
title: "messages.stickerSetNotModified"
description: "Telegram type messages.stickerSetNotModified returning messages.StickerSet."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.stickerSetNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd3f924eb"
---

## Signature

```tl
messages.stickerSetNotModified#d3f924eb = messages.StickerSet;
```

## Result type

`messages.StickerSet`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import MessagesStickerSetNotModified
```

Public access: `miniproto.raw.types.MessagesStickerSetNotModified`.

## Result family

[`messages.StickerSet`](/reference/telegram/types/results/messages-sticker-set/)

## Relationships

- Result family: [`messages.StickerSet`](/reference/telegram/types/results/messages-sticker-set/)
- Related constructors: [`messages.stickerSet`](/reference/telegram/types/messages/sticker-set/)
- Accepted by: [`updateNewStickerSet`](/reference/telegram/types/base/update-new-sticker-set/)
- Returned by: [`messages.getStickerSet()`](/reference/telegram/functions/messages/get-sticker-set/), [`stickers.addStickerToSet()`](/reference/telegram/functions/stickers/add-sticker-to-set/), [`stickers.changeSticker()`](/reference/telegram/functions/stickers/change-sticker/), [`stickers.changeStickerPosition()`](/reference/telegram/functions/stickers/change-sticker-position/), [`stickers.createStickerSet()`](/reference/telegram/functions/stickers/create-sticker-set/), [`stickers.removeStickerFromSet()`](/reference/telegram/functions/stickers/remove-sticker-from-set/), [`stickers.renameStickerSet()`](/reference/telegram/functions/stickers/rename-sticker-set/), [`stickers.replaceSticker()`](/reference/telegram/functions/stickers/replace-sticker/), [`stickers.setStickerSetThumb()`](/reference/telegram/functions/stickers/set-sticker-set-thumb/)

[Schema sources](/reference/telegram/#provenance)
