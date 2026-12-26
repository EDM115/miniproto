---
title: "FILE_PART_TOO_BIG"
description: "The uploaded file part is too big."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILE_PART_TOO_BIG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The uploaded file part is too big.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`upload.saveBigFilePart()`](/reference/telegram/functions/upload/save-big-file-part/)

## Python error class

```python
from miniproto.errors import FilePartTooBig
```

Public access: `miniproto.errors.FilePartTooBig`.

[Schema sources](/reference/telegram/#provenance)
