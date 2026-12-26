---
title: "PHOTO_CROP_SIZE_SMALL"
description: "Photo is too small."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHOTO_CROP_SIZE_SMALL"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Photo is too small.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editPhoto()`](/reference/telegram/functions/channels/edit-photo/), [`messages.editChatPhoto()`](/reference/telegram/functions/messages/edit-chat-photo/), [`photos.updateProfilePhoto()`](/reference/telegram/functions/photos/update-profile-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/)

## Python error class

```python
from miniproto.errors import PhotoCropSizeSmall
```

Public access: `miniproto.errors.PhotoCropSizeSmall`.

[Schema sources](/reference/telegram/#provenance)
