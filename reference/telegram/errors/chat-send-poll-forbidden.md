# CHAT_SEND_POLL_FORBIDDEN

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chat-send-poll-forbidden/

You can't send polls in this chat.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md)

## Python error class

```python
from miniproto.errors import ChatSendPollForbidden
```

Public access: `miniproto.errors.ChatSendPollForbidden`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
