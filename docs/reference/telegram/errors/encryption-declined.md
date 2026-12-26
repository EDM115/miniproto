---
title: "ENCRYPTION_DECLINED"
description: "The secret chat was declined."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ENCRYPTION_DECLINED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The secret chat was declined.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import EncryptionDeclined
```

Public access: `miniproto.errors.EncryptionDeclined`.

[Schema sources](/reference/telegram/#provenance)
