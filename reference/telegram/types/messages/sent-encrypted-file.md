# messages.sentEncryptedFile

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/sent-encrypted-file/

## Signature

```tl
messages.sentEncryptedFile#9493ff32 date:int file:EncryptedFile = messages.SentEncryptedMessage;
```

## Result type

`messages.SentEncryptedMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |
| file | EncryptedFile | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSentEncryptedFile
```

Public access: `miniproto.raw.types.MessagesSentEncryptedFile`.

## Result family

[`messages.SentEncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sent-encrypted-message.md)

## Relationships

- Result family: [`messages.SentEncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sent-encrypted-message.md)
- Related constructors: [`messages.sentEncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sent-encrypted-message.md)
- Returned by: [`messages.sendEncrypted()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted.md), [`messages.sendEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-file.md), [`messages.sendEncryptedService()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-service.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
