# CHAT_RESTRICTED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chat-restricted/

You can't send messages in this chat, you were restricted.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.uploadMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-media.md)

## Python error class

```python
from miniproto.errors import ChatRestricted
```

Public access: `miniproto.errors.ChatRestricted`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
