---
title: "MAX_ID_INVALID"
description: "The provided max ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MAX_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided max ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`photos.getUserPhotos()`](/reference/telegram/functions/photos/get-user-photos/), [`stories.readStories()`](/reference/telegram/functions/stories/read-stories/)

## Python error class

```python
from miniproto.errors import MaxIdInvalid
```

Public access: `miniproto.errors.MaxIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
