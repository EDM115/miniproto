# SCHEDULE_BOT_NOT_ALLOWED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/schedule-bot-not-allowed/

Bots cannot schedule messages.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import ScheduleBotNotAllowed
```

Public access: `miniproto.errors.ScheduleBotNotAllowed`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
