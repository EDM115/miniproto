---
title: "STICKER_ID_INVALID"
description: "The provided sticker ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STICKER_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided sticker ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.faveSticker()`](/reference/telegram/functions/messages/fave-sticker/), [`messages.saveRecentSticker()`](/reference/telegram/functions/messages/save-recent-sticker/)

## Python error class

```python
from miniproto.errors import StickerIdInvalid
```

Public access: `miniproto.errors.StickerIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
