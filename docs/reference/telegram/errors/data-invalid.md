---
title: "DATA_INVALID"
description: "Encrypted data invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:DATA_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Encrypted data invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`help.getConfig()`](/reference/telegram/functions/help/get-config/), [`messages.getBotCallbackAnswer()`](/reference/telegram/functions/messages/get-bot-callback-answer/), [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/)

## Python error class

```python
from miniproto.errors import DataInvalid
```

Public access: `miniproto.errors.DataInvalid`.

[Schema sources](/reference/telegram/#provenance)
