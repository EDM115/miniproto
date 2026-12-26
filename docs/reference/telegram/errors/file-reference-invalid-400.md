---
title: "FILE_REFERENCE_INVALID"
description: "The specified [file reference](https://core.telegram.org/api/file-references) is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILE_REFERENCE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified [file reference](https://core.telegram.org/api/file-references) is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editPhoto()`](/reference/telegram/functions/channels/edit-photo/), [`upload.getFile()`](/reference/telegram/functions/upload/get-file/)

## Python error class

```python
from miniproto.errors import FileReferenceInvalid
```

Public access: `miniproto.errors.FileReferenceInvalid`.

[Schema sources](/reference/telegram/#provenance)
