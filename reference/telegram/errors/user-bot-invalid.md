# USER_BOT_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-bot-invalid/

User accounts must provide the `bot` method parameter when calling this method. If there is no such method parameter, this method can only be invoked by bot accounts.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.getBotInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-bot-info.md), [`bots.setBotInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/set-bot-info.md)

## Python error class

```python
from miniproto.errors import UserBotInvalid
```

Public access: `miniproto.errors.UserBotInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
