# messages.acceptEncryption()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/accept-encryption/

## Signature

```tl
messages.acceptEncryption#3dbc0415 peer:InputEncryptedChat g_b:bytes key_fingerprint:long = EncryptedChat;
```

## Result type

`EncryptedChat`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputEncryptedChat | — | — |  |
| g_b | bytes | — | — |  |
| key_fingerprint | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesAcceptEncryption
```

Public access: `miniproto.raw.functions.MessagesAcceptEncryption`.

## Result family

[`EncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-chat.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHAT_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/chat-id-invalid.md) | The provided chat id is invalid. |
| 400 | [`ENCRYPTION_ALREADY_ACCEPTED`](https://edm115.github.io/miniproto/reference/telegram/errors/encryption-already-accepted.md) | Secret chat already accepted. |
| 400 | [`ENCRYPTION_ALREADY_DECLINED`](https://edm115.github.io/miniproto/reference/telegram/errors/encryption-already-declined.md) | The secret chat was already declined. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputEncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-encrypted-chat.md)
Known selected constructors: [`inputEncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-chat.md)

## Returned types

[`EncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-chat.md)
Known selected constructors: [`encryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat.md), [`encryptedChatDiscarded`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-discarded.md), [`encryptedChatEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-empty.md), [`encryptedChatRequested`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-requested.md), [`encryptedChatWaiting`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-chat-waiting.md)

## Related methods

[`messages.readEncryptedHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-encrypted-history.md), [`messages.reportEncryptedSpam()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/report-encrypted-spam.md), [`messages.requestEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-encryption.md), [`messages.sendEncrypted()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted.md), [`messages.sendEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-file.md), [`messages.sendEncryptedService()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-service.md), [`messages.setEncryptedTyping()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-encrypted-typing.md), [`messages.uploadEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-encrypted-file.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
