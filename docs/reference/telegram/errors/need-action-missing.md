---
title: "NEED_ACTION_MISSING"
description: "The caller didn't specify a valid action (either save or suggest) for the contact profile photo upload."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:NEED_ACTION_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The caller didn't specify a valid action (either save or suggest) for the contact profile photo upload.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`photos.uploadContactProfilePhoto()`](/reference/telegram/functions/photos/upload-contact-profile-photo/)

## Python error class

```python
from miniproto.errors import NeedActionMissing
```

Public access: `miniproto.errors.NeedActionMissing`.

[Schema sources](/reference/telegram/#provenance)
