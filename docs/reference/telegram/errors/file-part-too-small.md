---
title: "FILE_PART_TOO_SMALL"
description: "The size of the uploaded file part is too small, please see the documentation for the allowed sizes."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILE_PART_TOO_SMALL"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The size of the uploaded file part is too small, please see the documentation for the allowed sizes.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`upload.saveBigFilePart()`](/reference/telegram/functions/upload/save-big-file-part/)

## Python error class

```python
from miniproto.errors import FilePartTooSmall
```

Public access: `miniproto.errors.FilePartTooSmall`.

[Schema sources](/reference/telegram/#provenance)
