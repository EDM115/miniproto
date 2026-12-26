# MESSAGE_NOT_MODIFIED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/message-not-modified/

The provided message data is identical to the previous message data, the message wasn't modified.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editInlineBotMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-inline-bot-message.md), [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.sendReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-reaction.md)

## Python error class

```python
from miniproto.errors import MessageNotModified
```

Public access: `miniproto.errors.MessageNotModified`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
