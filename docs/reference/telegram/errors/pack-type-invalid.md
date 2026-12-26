---
title: "PACK_TYPE_INVALID"
description: "The masks and emojis flags are mutually exclusive."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PACK_TYPE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The masks and emojis flags are mutually exclusive.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stickers.createStickerSet()`](/reference/telegram/functions/stickers/create-sticker-set/)

## Python error class

```python
from miniproto.errors import PackTypeInvalid
```

Public access: `miniproto.errors.PackTypeInvalid`.

[Schema sources](/reference/telegram/#provenance)
