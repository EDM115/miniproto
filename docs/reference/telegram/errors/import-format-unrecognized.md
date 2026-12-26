---
title: "IMPORT_FORMAT_UNRECOGNIZED"
description: "The specified chat export file was exported from an unsupported chat app."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:IMPORT_FORMAT_UNRECOGNIZED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified chat export file was exported from an unsupported chat app.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.checkHistoryImport()`](/reference/telegram/functions/messages/check-history-import/), [`messages.initHistoryImport()`](/reference/telegram/functions/messages/init-history-import/)

## Python error class

```python
from miniproto.errors import ImportFormatUnrecognized
```

Public access: `miniproto.errors.ImportFormatUnrecognized`.

[Schema sources](/reference/telegram/#provenance)
