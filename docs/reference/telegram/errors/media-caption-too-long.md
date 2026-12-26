---
title: "MEDIA_CAPTION_TOO_LONG"
description: "The caption is too long."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MEDIA_CAPTION_TOO_LONG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The caption is too long.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/)

## Python error class

```python
from miniproto.errors import MediaCaptionTooLong
```

Public access: `miniproto.errors.MediaCaptionTooLong`.

[Schema sources](/reference/telegram/#provenance)
