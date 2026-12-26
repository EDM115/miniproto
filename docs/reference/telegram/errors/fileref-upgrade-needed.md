---
title: "FILEREF_UPGRADE_NEEDED"
description: "The client has to be updated in order to support [file references](https://core.telegram.org/api/file-references)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:FILEREF_UPGRADE_NEEDED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The client has to be updated in order to support [file references](https://core.telegram.org/api/file-references).

## Error details

- code: 406
- parameterized: no
- mapped methods: [`upload.getFile()`](/reference/telegram/functions/upload/get-file/)

## Python error class

```python
from miniproto.errors import FilerefUpgradeNeeded
```

Public access: `miniproto.errors.FilerefUpgradeNeeded`.

[Schema sources](/reference/telegram/#provenance)
