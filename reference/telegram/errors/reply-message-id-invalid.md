# REPLY_MESSAGE_ID_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/reply-message-id-invalid/

The specified reply-to message ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendScreenshotNotification()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-screenshot-notification.md)

## Python error class

```python
from miniproto.errors import ReplyMessageIdInvalid
```

Public access: `miniproto.errors.ReplyMessageIdInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
