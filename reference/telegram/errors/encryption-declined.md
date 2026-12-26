# ENCRYPTION_DECLINED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/encryption-declined/

The secret chat was declined.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendEncrypted()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted.md), [`messages.sendEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-file.md), [`messages.sendEncryptedService()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-service.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import EncryptionDeclined
```

Public access: `miniproto.errors.EncryptionDeclined`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
