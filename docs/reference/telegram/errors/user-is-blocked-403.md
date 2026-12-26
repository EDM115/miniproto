---
title: "USER_IS_BLOCKED"
description: "You were blocked by this user."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:USER_IS_BLOCKED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You were blocked by this user.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.requestEncryption()`](/reference/telegram/functions/messages/request-encryption/), [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/), [`phone.requestCall()`](/reference/telegram/functions/phone/request-call/)

## Python error class

```python
from miniproto.errors import UserIsBlocked403
```

Public access: `miniproto.errors.UserIsBlocked403`.

[Schema sources](/reference/telegram/#provenance)
