---
title: "DATA_TOO_LONG"
description: "Data too long."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:DATA_TOO_LONG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Data too long.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/)

## Python error class

```python
from miniproto.errors import DataTooLong
```

Public access: `miniproto.errors.DataTooLong`.

[Schema sources](/reference/telegram/#provenance)
