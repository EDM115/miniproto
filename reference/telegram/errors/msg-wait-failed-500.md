# MSG_WAIT_FAILED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/msg-wait-failed-500/

A waiting call returned an error.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.receivedQueue()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/received-queue.md), [`messages.sendEncrypted()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted.md), [`messages.sendEncryptedService()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-service.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import MsgWaitFailed500
```

Public access: `miniproto.errors.MsgWaitFailed500`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
