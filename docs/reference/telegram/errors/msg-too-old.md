---
title: "MSG_TOO_OLD"
description: "[`chat_read_mark_expire_period` seconds](https://core.telegram.org/api/config#chat-read-mark-expire-period) have passed since the message was sent, read receipts were deleted."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MSG_TOO_OLD"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

[`chat_read_mark_expire_period` seconds](https://core.telegram.org/api/config#chat-read-mark-expire-period) have passed since the message was sent, read receipts were deleted.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getMessageReadParticipants()`](/reference/telegram/functions/messages/get-message-read-participants/)

## Python error class

```python
from miniproto.errors import MsgTooOld
```

Public access: `miniproto.errors.MsgTooOld`.

[Schema sources](/reference/telegram/#provenance)
