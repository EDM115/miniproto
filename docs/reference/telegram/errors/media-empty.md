---
title: "MEDIA_EMPTY"
description: "The provided media object is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MEDIA_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided media object is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.getAttachedStickers()`](/reference/telegram/functions/messages/get-attached-stickers/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/), [`stories.sendStory()`](/reference/telegram/functions/stories/send-story/)

## Python error class

```python
from miniproto.errors import MediaEmpty
```

Public access: `miniproto.errors.MediaEmpty`.

[Schema sources](/reference/telegram/#provenance)
