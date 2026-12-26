# CHAT_SEND_PHOTOS_FORBIDDEN

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chat-send-photos-forbidden/

You can't send photos in this chat.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md)

## Python error class

```python
from miniproto.errors import ChatSendPhotosForbidden
```

Public access: `miniproto.errors.ChatSendPhotosForbidden`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
