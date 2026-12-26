---
title: "MESSAGE_TOO_LONG"
description: "The provided message is too long."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MESSAGE_TOO_LONG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided message is too long.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.setBotCallbackAnswer()`](/reference/telegram/functions/messages/set-bot-callback-answer/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/), [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/), [`messages.updateDialogFilter()`](/reference/telegram/functions/messages/update-dialog-filter/), [`payments.getPaymentForm()`](/reference/telegram/functions/payments/get-payment-form/)

## Python error class

```python
from miniproto.errors import MessageTooLong
```

Public access: `miniproto.errors.MessageTooLong`.

[Schema sources](/reference/telegram/#provenance)
