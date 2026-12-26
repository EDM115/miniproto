# FROM_MESSAGE_BOT_DISABLED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/from-message-bot-disabled/

Bots can't use fromMessage min constructors.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`updates.getChannelDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-channel-difference.md), [`users.getUsers()`](https://edm115.github.io/miniproto/reference/telegram/functions/users/get-users.md)

## Python error class

```python
from miniproto.errors import FromMessageBotDisabled
```

Public access: `miniproto.errors.FromMessageBotDisabled`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
