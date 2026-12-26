---
title: "PHOTO_INVALID_DIMENSIONS"
description: "The photo dimensions are invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHOTO_INVALID_DIMENSIONS"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The photo dimensions are invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.uploadMedia()`](/reference/telegram/functions/messages/upload-media/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/)

## Python error class

```python
from miniproto.errors import PhotoInvalidDimensions
```

Public access: `miniproto.errors.PhotoInvalidDimensions`.

[Schema sources](/reference/telegram/#provenance)
