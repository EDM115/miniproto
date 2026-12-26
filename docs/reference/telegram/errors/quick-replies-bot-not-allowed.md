---
title: "QUICK_REPLIES_BOT_NOT_ALLOWED"
description: "[Quick replies](https://core.telegram.org/api/business#quick-reply-shortcuts) cannot be used by bots."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:QUICK_REPLIES_BOT_NOT_ALLOWED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

[Quick replies](https://core.telegram.org/api/business#quick-reply-shortcuts) cannot be used by bots.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

## Python error class

```python
from miniproto.errors import QuickRepliesBotNotAllowed
```

Public access: `miniproto.errors.QuickRepliesBotNotAllowed`.

[Schema sources](/reference/telegram/#provenance)
