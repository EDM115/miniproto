# encryptedChat

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat/

## Signature

```tl
encryptedChat#61f0d4c7 id:int access_hash:long date:int admin_id:long participant_id:long g_a_or_b:bytes key_fingerprint:long = EncryptedChat;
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
| g_a_or_b | bytes | — | — |  |
| key_fingerprint | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import EncryptedChat
```

Public access: `miniproto.raw.types.EncryptedChat`.

## Result family

[`EncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-chat.md)

## Relationships

- Result family: [`EncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-chat.md)
- Related constructors: [`encryptedChatDiscarded`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-discarded.md), [`encryptedChatEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-empty.md), [`encryptedChatRequested`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-requested.md), [`encryptedChatWaiting`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-waiting.md)
- Accepted by: [`updateEncryption`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-encryption.md)
- Returned by: [`messages.acceptEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/accept-encryption.md), [`messages.requestEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-encryption.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
