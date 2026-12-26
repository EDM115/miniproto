---
title: "ENCRYPTION_ID_INVALID"
description: "The provided secret chat ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ENCRYPTION_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided secret chat ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.discardEncryption()`](/reference/telegram/functions/messages/discard-encryption/), [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/)

## Python error class

```python
from miniproto.errors import EncryptionIdInvalid
```

Public access: `miniproto.errors.EncryptionIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
