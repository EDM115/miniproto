---
title: "FILE_PART_SIZE_INVALID"
description: "The provided file part size is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILE_PART_SIZE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided file part size is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`upload.saveBigFilePart()`](/reference/telegram/functions/upload/save-big-file-part/)

## Python error class

```python
from miniproto.errors import FilePartSizeInvalid
```

Public access: `miniproto.errors.FilePartSizeInvalid`.

[Schema sources](/reference/telegram/#provenance)
