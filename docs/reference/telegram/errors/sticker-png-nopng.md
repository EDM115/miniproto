---
title: "STICKER_PNG_NOPNG"
description: "One of the specified stickers is not a valid PNG file."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STICKER_PNG_NOPNG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

One of the specified stickers is not a valid PNG file.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stickers.addStickerToSet()`](/reference/telegram/functions/stickers/add-sticker-to-set/), [`stickers.createStickerSet()`](/reference/telegram/functions/stickers/create-sticker-set/)

## Python error class

```python
from miniproto.errors import StickerPngNopng
```

Public access: `miniproto.errors.StickerPngNopng`.

[Schema sources](/reference/telegram/#provenance)
