# USER_BOT_TO_BOT_DISABLED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-bot-to-bot-disabled/

Bot-to-bot messaging is disabled because one of the two bots hasn't enabled the Bot to Bot setting in @BotFather.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import UserBotToBotDisabled
```

Public access: `miniproto.errors.UserBotToBotDisabled`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
