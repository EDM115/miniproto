---
title: "STICKER_INVALID"
description: "The provided sticker is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STICKER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided sticker is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stickers.changeSticker()`](/reference/telegram/functions/stickers/change-sticker/), [`stickers.changeStickerPosition()`](/reference/telegram/functions/stickers/change-sticker-position/), [`stickers.removeStickerFromSet()`](/reference/telegram/functions/stickers/remove-sticker-from-set/), [`stickers.replaceSticker()`](/reference/telegram/functions/stickers/replace-sticker/)

## Python error class

```python
from miniproto.errors import StickerInvalid
```

Public access: `miniproto.errors.StickerInvalid`.

[Schema sources](/reference/telegram/#provenance)
