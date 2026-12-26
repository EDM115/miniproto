---
title: "FILE_REFERENCE_%d_EMPTY"
description: "The file reference of the media file at offset %d in the multi_media array is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILE_REFERENCE_%d_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The file reference of the media file at offset %d in the multi_media array is invalid.

## Error details

- code: 400
- parameterized: yes
- mapped methods: [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

## Python error class

```python
from miniproto.errors import FileReferenceEmptyValue
```

Public access: `miniproto.errors.FileReferenceEmptyValue`.

[Schema sources](/reference/telegram/#provenance)
