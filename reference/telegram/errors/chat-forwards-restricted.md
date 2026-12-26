# CHAT_FORWARDS_RESTRICTED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chat-forwards-restricted/

You can't forward messages from a protected chat.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md)

## Python error class

```python
from miniproto.errors import ChatForwardsRestricted
```

Public access: `miniproto.errors.ChatForwardsRestricted`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
