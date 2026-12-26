---
title: "FILE_REFERENCE_EXPIRED"
description: "File reference expired, it must be refetched as described in [the documentation](https://core.telegram.org/api/file-references)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILE_REFERENCE_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

File reference expired, it must be refetched as described in [the documentation](https://core.telegram.org/api/file-references).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`upload.getFile()`](/reference/telegram/functions/upload/get-file/)

## Python error class

```python
from miniproto.errors import FileReferenceExpired
```

Public access: `miniproto.errors.FileReferenceExpired`.

[Schema sources](/reference/telegram/#provenance)
