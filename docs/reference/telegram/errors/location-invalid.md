---
title: "LOCATION_INVALID"
description: "The provided location is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:LOCATION_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided location is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`photos.updateProfilePhoto()`](/reference/telegram/functions/photos/update-profile-photo/), [`upload.getFile()`](/reference/telegram/functions/upload/get-file/), [`upload.getFileHashes()`](/reference/telegram/functions/upload/get-file-hashes/), [`upload.getWebFile()`](/reference/telegram/functions/upload/get-web-file/), [`upload.reuploadCdnFile()`](/reference/telegram/functions/upload/reupload-cdn-file/)

## Python error class

```python
from miniproto.errors import LocationInvalid
```

Public access: `miniproto.errors.LocationInvalid`.

[Schema sources](/reference/telegram/#provenance)
