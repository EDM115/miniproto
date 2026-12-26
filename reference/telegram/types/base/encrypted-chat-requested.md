# encryptedChatRequested

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-requested/

## Signature

```tl
encryptedChatRequested#48f1d94c flags:# folder_id:flags.0?int id:int access_hash:long date:int admin_id:long participant_id:long g_a:bytes = EncryptedChat;
```

## Result type

`EncryptedChat`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| folder_id | flags.0?int | flags.0 | — |  |
| id | int | — | — |  |
| access_hash | long | — | — |  |
| date | int | — | — |  |
| admin_id | long | — | — |  |
| participant_id | long | — | — |  |
| g_a | bytes | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| folder_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import EncryptedChatRequested
```

Public access: `miniproto.raw.types.EncryptedChatRequested`.

## Result family

[`EncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-chat.md)

## Relationships

- Result family: [`EncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-chat.md)
- Related constructors: [`encryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat.md), [`encryptedChatDiscarded`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-discarded.md), [`encryptedChatEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-empty.md), [`encryptedChatWaiting`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-waiting.md)
- Accepted by: [`updateEncryption`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-encryption.md)
- Returned by: [`messages.acceptEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/accept-encryption.md), [`messages.requestEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-encryption.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
