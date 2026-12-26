# USER_BOT_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/user-bot-invalid-403/

User accounts must provide the `bot` method parameter when calling this method. If there is no such method parameter, this method can only be invoked by bot accounts.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.setBotGuestChatResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-bot-guest-chat-result.md), [`messages.setInlineBotResults()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-inline-bot-results.md)

## Python error class

```python
from miniproto.errors import UserBotInvalid403
```

Public access: `miniproto.errors.UserBotInvalid403`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
