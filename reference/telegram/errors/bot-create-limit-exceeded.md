# BOT_CREATE_LIMIT_EXCEEDED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/bot-create-limit-exceeded/

The current user already owns the maximum allowed number of owned bots, as specified by [`bots_create_limit_default` &raquo;](https://core.telegram.org/api/config#bots-create-limit-default) and [`bots_create_limit_premium` &raquo;](https://core.telegram.org/api/config#bots-create-limit-premium); if the current user doesn't have Telegram Premium, upgrading to Premium will allow them to create more bots.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.createBot()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/create-bot.md)

## Python error class

```python
from miniproto.errors import BotCreateLimitExceeded
```

Public access: `miniproto.errors.BotCreateLimitExceeded`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
