---
title: "WEBPAGE_NOT_FOUND"
description: "A preview for the specified webpage `url` could not be generated."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:WEBPAGE_NOT_FOUND"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A preview for the specified webpage `url` could not be generated.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import WebpageNotFound
```

Public access: `miniproto.errors.WebpageNotFound`.

[Schema sources](/reference/telegram/#provenance)
