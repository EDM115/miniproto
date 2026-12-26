---
title: "FILE_REFERENCE_%d_INVALID"
description: "The [file reference](https://core.telegram.org/api/file-references) of the media file at index %d in the passed media array is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILE_REFERENCE_%d_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The [file reference](https://core.telegram.org/api/file-references) of the media file at index %d in the passed media array is invalid.

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

## Python error class

```python
from miniproto.errors import FileReferenceInvalidValue
```

Public access: `miniproto.errors.FileReferenceInvalidValue`.

[Schema sources](/reference/telegram/#provenance)
