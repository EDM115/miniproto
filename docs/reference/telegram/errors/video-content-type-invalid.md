---
title: "VIDEO_CONTENT_TYPE_INVALID"
description: "The video's content type is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:VIDEO_CONTENT_TYPE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The video's content type is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import VideoContentTypeInvalid
```

Public access: `miniproto.errors.VideoContentTypeInvalid`.

[Schema sources](/reference/telegram/#provenance)
