---
title: "PHOTO_INVALID"
description: "Photo invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHOTO_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Photo invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editPhoto()`](/reference/telegram/functions/channels/edit-photo/), [`messages.editChatPhoto()`](/reference/telegram/functions/messages/edit-chat-photo/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/)

## Python error class

```python
from miniproto.errors import PhotoInvalid
```

Public access: `miniproto.errors.PhotoInvalid`.

[Schema sources](/reference/telegram/#provenance)
