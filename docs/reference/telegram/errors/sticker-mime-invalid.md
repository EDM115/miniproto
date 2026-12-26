---
title: "STICKER_MIME_INVALID"
description: "The specified sticker MIME type is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STICKER_MIME_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified sticker MIME type is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editPhoto()`](/reference/telegram/functions/channels/edit-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/)

## Python error class

```python
from miniproto.errors import StickerMimeInvalid
```

Public access: `miniproto.errors.StickerMimeInvalid`.

[Schema sources](/reference/telegram/#provenance)
