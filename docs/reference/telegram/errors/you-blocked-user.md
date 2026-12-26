---
title: "YOU_BLOCKED_USER"
description: "You blocked this user."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:YOU_BLOCKED_USER"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You blocked this user.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/), `messages.forwardMessage` (unavailable in this API snapshot), [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.requestWebView()`](/reference/telegram/functions/messages/request-web-view/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendScreenshotNotification()`](/reference/telegram/functions/messages/send-screenshot-notification/)

## Python error class

```python
from miniproto.errors import YouBlockedUser
```

Public access: `miniproto.errors.YouBlockedUser`.

[Schema sources](/reference/telegram/#provenance)
