# encryptedChatWaiting

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-waiting/

## Signature

```tl
encryptedChatWaiting#66b25953 id:int access_hash:long date:int admin_id:long participant_id:long = EncryptedChat;
```

## Result type

`EncryptedChat`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |
| access_hash | long | — | — |  |
| date | int | — | — |  |
| admin_id | long | — | — |  |
| participant_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import EncryptedChatWaiting
```

Public access: `miniproto.raw.types.EncryptedChatWaiting`.

## Result family

[`EncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-chat.md)

## Relationships

- Result family: [`EncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-chat.md)
- Related constructors: [`encryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat.md), [`encryptedChatDiscarded`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-discarded.md), [`encryptedChatEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-empty.md), [`encryptedChatRequested`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-requested.md)
- Accepted by: [`updateEncryption`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-encryption.md)
- Returned by: [`messages.acceptEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/accept-encryption.md), [`messages.requestEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-encryption.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
