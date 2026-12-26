# CHAT_SEND_AUDIOS_FORBIDDEN

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chat-send-audios-forbidden/

You can't send audio messages in this chat.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md)

## Python error class

```python
from miniproto.errors import ChatSendAudiosForbidden
```

Public access: `miniproto.errors.ChatSendAudiosForbidden`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
