---
title: "FILE_PART_INVALID"
description: "The file part number is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILE_PART_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The file part number is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`upload.saveBigFilePart()`](/reference/telegram/functions/upload/save-big-file-part/), [`upload.saveFilePart()`](/reference/telegram/functions/upload/save-file-part/)

## Python error class

```python
from miniproto.errors import FilePartInvalid
```

Public access: `miniproto.errors.FilePartInvalid`.

[Schema sources](/reference/telegram/#provenance)
