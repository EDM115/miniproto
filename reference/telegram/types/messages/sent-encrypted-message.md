# messages.sentEncryptedMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/sent-encrypted-message/

## Signature

```tl
messages.sentEncryptedMessage#560f8935 date:int = messages.SentEncryptedMessage;
```

## Result type

`messages.SentEncryptedMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSentEncryptedMessage
```

Public access: `miniproto.raw.types.MessagesSentEncryptedMessage`.

## Result family

[`messages.SentEncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sent-encrypted-message.md)

## Relationships

- Result family: [`messages.SentEncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sent-encrypted-message.md)
- Related constructors: [`messages.sentEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sent-encrypted-file.md)
- Returned by: [`messages.sendEncrypted()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted.md), [`messages.sendEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-file.md), [`messages.sendEncryptedService()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-service.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
