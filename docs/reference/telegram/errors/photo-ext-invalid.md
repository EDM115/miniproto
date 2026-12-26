---
title: "PHOTO_EXT_INVALID"
description: "The extension of the photo is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHOTO_EXT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The extension of the photo is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editPhoto()`](/reference/telegram/functions/channels/edit-photo/), [`messages.editChatPhoto()`](/reference/telegram/functions/messages/edit-chat-photo/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.uploadMedia()`](/reference/telegram/functions/messages/upload-media/), [`photos.updateProfilePhoto()`](/reference/telegram/functions/photos/update-profile-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/)

## Python error class

```python
from miniproto.errors import PhotoExtInvalid
```

Public access: `miniproto.errors.PhotoExtInvalid`.

[Schema sources](/reference/telegram/#provenance)
