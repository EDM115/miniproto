# REPLY_MARKUP_TOO_LONG

Source: https://edm115.github.io/miniproto/reference/telegram/errors/reply-markup-too-long/

The specified reply_markup is too long.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import ReplyMarkupTooLong
```

Public access: `miniproto.errors.ReplyMarkupTooLong`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
