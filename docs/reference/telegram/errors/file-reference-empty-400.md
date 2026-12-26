---
title: "FILE_REFERENCE_EMPTY"
description: "An empty [file reference](https://core.telegram.org/api/file-references) was specified."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILE_REFERENCE_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

An empty [file reference](https://core.telegram.org/api/file-references) was specified.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`upload.getFile()`](/reference/telegram/functions/upload/get-file/)

## Python error class

```python
from miniproto.errors import FileReferenceEmpty
```

Public access: `miniproto.errors.FileReferenceEmpty`.

[Schema sources](/reference/telegram/#provenance)
