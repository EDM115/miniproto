---
title: "FILE_PART_SIZE_CHANGED"
description: "Provided file part size has changed."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILE_PART_SIZE_CHANGED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Provided file part size has changed.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`upload.saveBigFilePart()`](/reference/telegram/functions/upload/save-big-file-part/)

## Python error class

```python
from miniproto.errors import FilePartSizeChanged
```

Public access: `miniproto.errors.FilePartSizeChanged`.

[Schema sources](/reference/telegram/#provenance)
