---
title: "STICKER_VIDEO_NODOC"
description: "You must send the video sticker as a document."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STICKER_VIDEO_NODOC"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You must send the video sticker as a document.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stickers.createStickerSet()`](/reference/telegram/functions/stickers/create-sticker-set/)

## Python error class

```python
from miniproto.errors import StickerVideoNodoc
```

Public access: `miniproto.errors.StickerVideoNodoc`.

[Schema sources](/reference/telegram/#provenance)
