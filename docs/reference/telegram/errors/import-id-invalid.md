---
title: "IMPORT_ID_INVALID"
description: "The specified import ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:IMPORT_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified import ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.startHistoryImport()`](/reference/telegram/functions/messages/start-history-import/), [`messages.uploadImportedMedia()`](/reference/telegram/functions/messages/upload-imported-media/)

## Python error class

```python
from miniproto.errors import ImportIdInvalid
```

Public access: `miniproto.errors.ImportIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
