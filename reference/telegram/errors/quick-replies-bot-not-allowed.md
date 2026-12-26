# QUICK_REPLIES_BOT_NOT_ALLOWED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/quick-replies-bot-not-allowed/

[Quick replies](https://core.telegram.org/api/business#quick-reply-shortcuts) cannot be used by bots.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md)

## Python error class

```python
from miniproto.errors import QuickRepliesBotNotAllowed
```

Public access: `miniproto.errors.QuickRepliesBotNotAllowed`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
