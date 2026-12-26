# encryptedChatDiscarded

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-discarded/

## Signature

```tl
encryptedChatDiscarded#1e1c7c45 flags:# history_deleted:flags.0?true id:int = EncryptedChat;
```

## Result type

`EncryptedChat`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| history_deleted | flags.0?true | flags.0 | — |  |
| id | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| history_deleted | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import EncryptedChatDiscarded
```

Public access: `miniproto.raw.types.EncryptedChatDiscarded`.

## Result family

[`EncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-chat.md)

## Relationships

- Result family: [`EncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-chat.md)
- Related constructors: [`encryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat.md), [`encryptedChatEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-empty.md), [`encryptedChatRequested`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-requested.md), [`encryptedChatWaiting`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-waiting.md)
- Accepted by: [`updateEncryption`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-encryption.md)
- Returned by: [`messages.acceptEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/accept-encryption.md), [`messages.requestEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-encryption.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
