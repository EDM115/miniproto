---
title: "STICKERSET_INVALID"
description: "The provided sticker set is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STICKERSET_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided sticker set is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getStickerSet()`](/reference/telegram/functions/messages/get-sticker-set/), [`messages.installStickerSet()`](/reference/telegram/functions/messages/install-sticker-set/), [`messages.uninstallStickerSet()`](/reference/telegram/functions/messages/uninstall-sticker-set/), [`stickers.addStickerToSet()`](/reference/telegram/functions/stickers/add-sticker-to-set/), [`stickers.deleteStickerSet()`](/reference/telegram/functions/stickers/delete-sticker-set/), [`stickers.renameStickerSet()`](/reference/telegram/functions/stickers/rename-sticker-set/), [`stickers.setStickerSetThumb()`](/reference/telegram/functions/stickers/set-sticker-set-thumb/)

## Python error class

```python
from miniproto.errors import StickersetInvalid
```

Public access: `miniproto.errors.StickersetInvalid`.

[Schema sources](/reference/telegram/#provenance)
