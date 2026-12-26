# inputEncryptedChat

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-chat/

## Signature

```tl
inputEncryptedChat#f141b5e1 chat_id:int access_hash:long = InputEncryptedChat;
```

## Result type

`InputEncryptedChat`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chat_id | int | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputEncryptedChat
```

Public access: `miniproto.raw.types.InputEncryptedChat`.

## Result family

[`InputEncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-encrypted-chat.md)

## Relationships

- Result family: [`InputEncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-encrypted-chat.md)
- Accepted by: [`messages.acceptEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/accept-encryption.md), [`messages.readEncryptedHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-encrypted-history.md), [`messages.reportEncryptedSpam()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/report-encrypted-spam.md), [`messages.sendEncrypted()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted.md), [`messages.sendEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-file.md), [`messages.sendEncryptedService()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-service.md), [`messages.setEncryptedTyping()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-encrypted-typing.md), [`messages.uploadEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-encrypted-file.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
