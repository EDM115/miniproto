---
title: "FOLDER_ID_EMPTY"
description: "An empty folder ID was specified."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FOLDER_ID_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 234
schema_source: "tdlib"
---

An empty folder ID was specified.

## Error details

- code: 400
- parameterized: no
- mapped methods: `folders.deleteFolder` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import FolderIdEmpty
```

Public access: `miniproto.errors.FolderIdEmpty`.

[Schema sources](/reference/telegram/#provenance)
