---
title: "MSG_WAIT_FAILED"
description: "A waiting call returned an error."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MSG_WAIT_FAILED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A waiting call returned an error.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.readEncryptedHistory()`](/reference/telegram/functions/messages/read-encrypted-history/), [`messages.receivedQueue()`](/reference/telegram/functions/messages/received-queue/), [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/)

## Python error class

```python
from miniproto.errors import MsgWaitFailed
```

Public access: `miniproto.errors.MsgWaitFailed`.

[Schema sources](/reference/telegram/#provenance)
