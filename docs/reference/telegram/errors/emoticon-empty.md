---
title: "EMOTICON_EMPTY"
description: "The emoji is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:EMOTICON_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The emoji is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getStickers()`](/reference/telegram/functions/messages/get-stickers/), [`messages.searchCustomEmoji()`](/reference/telegram/functions/messages/search-custom-emoji/)

## Python error class

```python
from miniproto.errors import EmoticonEmpty
```

Public access: `miniproto.errors.EmoticonEmpty`.

[Schema sources](/reference/telegram/#provenance)
