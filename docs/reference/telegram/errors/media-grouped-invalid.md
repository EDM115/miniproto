---
title: "MEDIA_GROUPED_INVALID"
description: "You tried to send media of different types in an album."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MEDIA_GROUPED_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You tried to send media of different types in an album.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/)

## Python error class

```python
from miniproto.errors import MediaGroupedInvalid
```

Public access: `miniproto.errors.MediaGroupedInvalid`.

[Schema sources](/reference/telegram/#provenance)
