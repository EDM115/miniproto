# MSG_TOO_OLD

Source: https://edm115.github.io/miniproto/reference/telegram/errors/msg-too-old/

[`chat_read_mark_expire_period` seconds](https://core.telegram.org/api/config#chat-read-mark-expire-period) have passed since the message was sent, read receipts were deleted.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getMessageReadParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-message-read-participants.md)

## Python error class

```python
from miniproto.errors import MsgTooOld
```

Public access: `miniproto.errors.MsgTooOld`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
