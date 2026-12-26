---
title: "STICKER_THUMB_PNG_NOPNG"
description: "Incorrect stickerset thumb file provided, PNG / WEBP expected."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STICKER_THUMB_PNG_NOPNG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Incorrect stickerset thumb file provided, PNG / WEBP expected.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stickers.createStickerSet()`](/reference/telegram/functions/stickers/create-sticker-set/), [`stickers.setStickerSetThumb()`](/reference/telegram/functions/stickers/set-sticker-set-thumb/)

## Python error class

```python
from miniproto.errors import StickerThumbPngNopng
```

Public access: `miniproto.errors.StickerThumbPngNopng`.

[Schema sources](/reference/telegram/#provenance)
