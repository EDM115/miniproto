---
title: "MESSAGE_EMPTY"
description: "The provided message is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MESSAGE_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided message is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: `auth.sendInvites` (unavailable in this API snapshot), [`messages.composeMessageWithAI()`](/reference/telegram/functions/messages/compose-message-with-ai/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.getWebPagePreview()`](/reference/telegram/functions/messages/get-web-page-preview/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import MessageEmpty
```

Public access: `miniproto.errors.MessageEmpty`.

[Schema sources](/reference/telegram/#provenance)
