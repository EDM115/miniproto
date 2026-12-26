# CHAT_SEND_PLAIN_FORBIDDEN

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chat-send-plain-forbidden/

You can't send non-media (text) messages in this chat.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import ChatSendPlainForbidden
```

Public access: `miniproto.errors.ChatSendPlainForbidden`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
