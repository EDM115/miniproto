---
title: "FILE_PART_LENGTH_INVALID"
description: "The length of a file part is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILE_PART_LENGTH_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The length of a file part is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.uploadMedia()`](/reference/telegram/functions/messages/upload-media/)

## Python error class

```python
from miniproto.errors import FilePartLengthInvalid
```

Public access: `miniproto.errors.FilePartLengthInvalid`.

[Schema sources](/reference/telegram/#provenance)
