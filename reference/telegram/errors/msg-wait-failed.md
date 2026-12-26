# MSG_WAIT_FAILED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/msg-wait-failed/

A waiting call returned an error.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.readEncryptedHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-encrypted-history.md), [`messages.receivedQueue()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/received-queue.md), [`messages.sendEncrypted()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted.md), [`messages.sendEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-file.md), [`messages.sendEncryptedService()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-service.md)

## Python error class

```python
from miniproto.errors import MsgWaitFailed
```

Public access: `miniproto.errors.MsgWaitFailed`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
