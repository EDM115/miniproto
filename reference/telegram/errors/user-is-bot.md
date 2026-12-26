# USER_IS_BOT

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-is-bot/

Bots can't send messages to other bots.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.setTyping()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-typing.md)

## Python error class

```python
from miniproto.errors import UserIsBot
```

Public access: `miniproto.errors.UserIsBot`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
