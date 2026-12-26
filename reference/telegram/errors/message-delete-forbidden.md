# MESSAGE_DELETE_FORBIDDEN

Source: https://edm115.github.io/miniproto/reference/telegram/errors/message-delete-forbidden/

You can't delete one of the messages you tried to delete, most likely because it is a service message.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`channels.deleteMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/delete-messages.md), [`messages.deleteMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-messages.md), [`messages.deleteScheduledMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-scheduled-messages.md)

## Python error class

```python
from miniproto.errors import MessageDeleteForbidden
```

Public access: `miniproto.errors.MessageDeleteForbidden`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
