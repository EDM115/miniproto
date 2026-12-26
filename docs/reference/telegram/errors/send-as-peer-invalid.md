---
title: "SEND_AS_PEER_INVALID"
description: "You can't send messages as the specified peer."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SEND_AS_PEER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't send messages as the specified peer.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.requestWebView()`](/reference/telegram/functions/messages/request-web-view/), [`messages.saveDefaultSendAs()`](/reference/telegram/functions/messages/save-default-send-as/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/), [`messages.sendPaidReaction()`](/reference/telegram/functions/messages/send-paid-reaction/)

## Python error class

```python
from miniproto.errors import SendAsPeerInvalid
```

Public access: `miniproto.errors.SendAsPeerInvalid`.

[Schema sources](/reference/telegram/#provenance)
