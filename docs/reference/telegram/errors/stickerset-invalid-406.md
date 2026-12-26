---
title: "STICKERSET_INVALID"
description: "The provided sticker set is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:STICKERSET_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided sticker set is invalid.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`messages.getStickerSet()`](/reference/telegram/functions/messages/get-sticker-set/), [`messages.installStickerSet()`](/reference/telegram/functions/messages/install-sticker-set/), [`messages.uninstallStickerSet()`](/reference/telegram/functions/messages/uninstall-sticker-set/), [`stickers.addStickerToSet()`](/reference/telegram/functions/stickers/add-sticker-to-set/)

## Python error class

```python
from miniproto.errors import StickersetInvalid406
```

Public access: `miniproto.errors.StickersetInvalid406`.

[Schema sources](/reference/telegram/#provenance)
