---
title: "MSG_WAIT_FAILED"
description: "A waiting call returned an error."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:MSG_WAIT_FAILED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A waiting call returned an error.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.receivedQueue()`](/reference/telegram/functions/messages/received-queue/), [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import MsgWaitFailed500
```

Public access: `miniproto.errors.MsgWaitFailed500`.

[Schema sources](/reference/telegram/#provenance)
