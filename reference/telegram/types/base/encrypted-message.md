# encryptedMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-message/

## Signature

```tl
encryptedMessage#ed18c118 random_id:long chat_id:int date:int bytes:bytes file:EncryptedFile = EncryptedMessage;
```

## Result type

`EncryptedMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| random_id | long | — | — |  |
| chat_id | int | — | — |  |
| date | int | — | — |  |
| bytes | bytes | — | — |  |
| file | EncryptedFile | — | — |  |

## Python binding

```python
from miniproto.raw.types import EncryptedMessage
```

Public access: `miniproto.raw.types.EncryptedMessage`.

## Result family

[`EncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-message.md)

## Relationships

- Result family: [`EncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-message.md)
- Related constructors: [`encryptedMessageService`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-message-service.md)
- Accepted by: [`updateNewEncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-new-encrypted-message.md), [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceSlice`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
