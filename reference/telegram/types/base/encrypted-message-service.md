# encryptedMessageService

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-message-service/

## Signature

```tl
encryptedMessageService#23734b06 random_id:long chat_id:int date:int bytes:bytes = EncryptedMessage;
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

## Python binding

```python
from miniproto.raw.types import EncryptedMessageService
```

Public access: `miniproto.raw.types.EncryptedMessageService`.

## Result family

[`EncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-message.md)

## Relationships

- Result family: [`EncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-message.md)
- Related constructors: [`encryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-message.md)
- Accepted by: [`updateNewEncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-new-encrypted-message.md), [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceSlice`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
