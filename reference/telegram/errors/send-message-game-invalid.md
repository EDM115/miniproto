# SEND_MESSAGE_GAME_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/send-message-game-invalid/

An inputBotInlineMessageGame can only be contained in an inputBotInlineResultGame, not in an inputBotInlineResult/inputBotInlineResultPhoto/etc.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.savePreparedInlineMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/save-prepared-inline-message.md)

## Python error class

```python
from miniproto.errors import SendMessageGameInvalid
```

Public access: `miniproto.errors.SendMessageGameInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
