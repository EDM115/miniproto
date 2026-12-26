---
title: "PHOTO_FILE_MISSING"
description: "Profile photo file missing."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHOTO_FILE_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Profile photo file missing.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editPhoto()`](/reference/telegram/functions/channels/edit-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/)

## Python error class

```python
from miniproto.errors import PhotoFileMissing
```

Public access: `miniproto.errors.PhotoFileMissing`.

[Schema sources](/reference/telegram/#provenance)
