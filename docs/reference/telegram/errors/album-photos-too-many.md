---
title: "ALBUM_PHOTOS_TOO_MANY"
description: "You have uploaded too many profile photos, delete some before retrying."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ALBUM_PHOTOS_TOO_MANY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You have uploaded too many profile photos, delete some before retrying.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`photos.updateProfilePhoto()`](/reference/telegram/functions/photos/update-profile-photo/), [`photos.uploadProfilePhoto()`](/reference/telegram/functions/photos/upload-profile-photo/)

## Python error class

```python
from miniproto.errors import AlbumPhotosTooMany
```

Public access: `miniproto.errors.AlbumPhotosTooMany`.

[Schema sources](/reference/telegram/#provenance)
