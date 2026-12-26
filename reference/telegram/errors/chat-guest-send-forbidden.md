# CHAT_GUEST_SEND_FORBIDDEN

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chat-guest-send-forbidden/

You join the discussion group before commenting, see [here &raquo;](https://core.telegram.org/api/discussion#requiring-users-to-join-the-group) for more info.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import ChatGuestSendForbidden
```

Public access: `miniproto.errors.ChatGuestSendForbidden`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
