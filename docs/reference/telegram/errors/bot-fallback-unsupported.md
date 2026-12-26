---
title: "BOT_FALLBACK_UNSUPPORTED"
description: "The fallback flag can't be set for bots."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BOT_FALLBACK_UNSUPPORTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The fallback flag can't be set for bots.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`photos.updateProfilePhoto()`](/reference/telegram/functions/photos/update-profile-photo/)

## Python error class

```python
from miniproto.errors import BotFallbackUnsupported
```

Public access: `miniproto.errors.BotFallbackUnsupported`.

[Schema sources](/reference/telegram/#provenance)
