---
title: "PACK_SHORT_NAME_OCCUPIED"
description: "A stickerpack with this name already exists."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PACK_SHORT_NAME_OCCUPIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A stickerpack with this name already exists.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stickers.createStickerSet()`](/reference/telegram/functions/stickers/create-sticker-set/)

## Python error class

```python
from miniproto.errors import PackShortNameOccupied
```

Public access: `miniproto.errors.PackShortNameOccupied`.

[Schema sources](/reference/telegram/#provenance)
