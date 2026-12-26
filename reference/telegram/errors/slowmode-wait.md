# SLOWMODE_WAIT_%d

Source: https://edm115.github.io/miniproto/reference/telegram/errors/slowmode-wait/

Slowmode is enabled in this chat: wait %d seconds before sending another message to this chat.

## Error details

- code: 420
- parameterized: yes
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md)

## Python error class

```python
from miniproto.errors import SlowmodeWait
```

Public access: `miniproto.errors.SlowmodeWait`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
