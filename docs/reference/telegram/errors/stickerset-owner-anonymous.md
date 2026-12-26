---
title: "STICKERSET_OWNER_ANONYMOUS"
description: "Provided stickerset can't be installed as group stickerset to prevent admin deanonymization."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:STICKERSET_OWNER_ANONYMOUS"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Provided stickerset can't be installed as group stickerset to prevent admin deanonymization.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`channels.setStickers()`](/reference/telegram/functions/channels/set-stickers/)

## Python error class

```python
from miniproto.errors import StickersetOwnerAnonymous
```

Public access: `miniproto.errors.StickersetOwnerAnonymous`.

[Schema sources](/reference/telegram/#provenance)
