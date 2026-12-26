# SEND_AS_PEER_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/send-as-peer-invalid/

You can't send messages as the specified peer.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.requestWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-web-view.md), [`messages.saveDefaultSendAs()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-default-send-as.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md), [`messages.sendPaidReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-paid-reaction.md)

## Python error class

```python
from miniproto.errors import SendAsPeerInvalid
```

Public access: `miniproto.errors.SendAsPeerInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
