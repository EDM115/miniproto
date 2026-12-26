---
title: "WALLPAPER_INVALID"
description: "The specified wallpaper is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:WALLPAPER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified wallpaper is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.getMultiWallPapers()`](/reference/telegram/functions/account/get-multi-wall-papers/), [`account.getWallPaper()`](/reference/telegram/functions/account/get-wall-paper/), [`account.installWallPaper()`](/reference/telegram/functions/account/install-wall-paper/), [`account.saveWallPaper()`](/reference/telegram/functions/account/save-wall-paper/), [`messages.setChatWallPaper()`](/reference/telegram/functions/messages/set-chat-wall-paper/)

## Python error class

```python
from miniproto.errors import WallpaperInvalid
```

Public access: `miniproto.errors.WallpaperInvalid`.

[Schema sources](/reference/telegram/#provenance)
