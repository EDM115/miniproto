---
title: "STICKERPACK_STICKERS_TOO_MUCH"
description: "There are too many stickers in this stickerpack, you can't add any more."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STICKERPACK_STICKERS_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

There are too many stickers in this stickerpack, you can't add any more.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stickers.addStickerToSet()`](/reference/telegram/functions/stickers/add-sticker-to-set/)

## Python error class

```python
from miniproto.errors import StickerpackStickersTooMuch
```

Public access: `miniproto.errors.StickerpackStickersTooMuch`.

[Schema sources](/reference/telegram/#provenance)
