# encryptedChatEmpty

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-empty/

## Signature

```tl
encryptedChatEmpty#ab7ec0a0 id:int = EncryptedChat;
```

## Result type

`EncryptedChat`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import EncryptedChatEmpty
```

Public access: `miniproto.raw.types.EncryptedChatEmpty`.

## Result family

[`EncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-chat.md)

## Relationships

- Result family: [`EncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-chat.md)
- Related constructors: [`encryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat.md), [`encryptedChatDiscarded`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-discarded.md), [`encryptedChatRequested`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-requested.md), [`encryptedChatWaiting`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-waiting.md)
- Accepted by: [`updateEncryption`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-encryption.md)
- Returned by: [`messages.acceptEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/accept-encryption.md), [`messages.requestEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-encryption.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
