---
title: "FILE_PART_EMPTY"
description: "The provided file part is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILE_PART_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided file part is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`upload.saveBigFilePart()`](/reference/telegram/functions/upload/save-big-file-part/), [`upload.saveFilePart()`](/reference/telegram/functions/upload/save-file-part/)

## Python error class

```python
from miniproto.errors import FilePartEmpty
```

Public access: `miniproto.errors.FilePartEmpty`.

[Schema sources](/reference/telegram/#provenance)
