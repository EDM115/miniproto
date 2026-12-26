# messages.sendEncryptedService()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-service/

## Signature

```tl
messages.sendEncryptedService#32d439a4 peer:InputEncryptedChat random_id:long data:bytes = messages.SentEncryptedMessage;
```

## Result type

`messages.SentEncryptedMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputEncryptedChat | — | — |  |
| random_id | long | — | — |  |
| data | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesSendEncryptedService
```

Public access: `miniproto.raw.functions.MessagesSendEncryptedService`.

## Result family

[`messages.SentEncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sent-encrypted-message.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHAT_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/chat-id-invalid.md) | The provided chat id is invalid. |
| 400 | [`DATA_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/data-invalid.md) | Encrypted data invalid. |
| 400 | [`DATA_TOO_LONG`](https://edm115.github.io/miniproto/reference/telegram/errors/data-too-long.md) | Data too long. |
| 400 | [`ENCRYPTION_DECLINED`](https://edm115.github.io/miniproto/reference/telegram/errors/encryption-declined.md) | The secret chat was declined. |
| 400 | [`ENCRYPTION_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/encryption-id-invalid.md) | The provided secret chat ID is invalid. |
| 400 | [`MSG_WAIT_FAILED`](https://edm115.github.io/miniproto/reference/telegram/errors/msg-wait-failed.md) | A waiting call returned an error. |
| 400 | [`USER_IS_BLOCKED`](https://edm115.github.io/miniproto/reference/telegram/errors/user-is-blocked.md) | You were blocked by this user. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`USER_DELETED`](https://edm115.github.io/miniproto/reference/telegram/errors/user-deleted.md) | You can't send this secret message because the other participant deleted their account. |
| 403 | [`USER_IS_BLOCKED`](https://edm115.github.io/miniproto/reference/telegram/errors/user-is-blocked-403.md) | You were blocked by this user. |
| 500 | [`MSG_WAIT_FAILED`](https://edm115.github.io/miniproto/reference/telegram/errors/msg-wait-failed-500.md) | A waiting call returned an error. |

## Accepted types

[`InputEncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-encrypted-chat.md)
Known selected constructors: [`inputEncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-chat.md)

## Returned types

[`messages.SentEncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sent-encrypted-message.md)
Known selected constructors: [`messages.sentEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sent-encrypted-file.md), [`messages.sentEncryptedMessage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sent-encrypted-message.md)

## Related methods

[`messages.acceptEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/accept-encryption.md), [`messages.readEncryptedHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-encrypted-history.md), [`messages.reportEncryptedSpam()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/report-encrypted-spam.md), [`messages.sendEncrypted()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted.md), [`messages.sendEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-file.md), [`messages.setEncryptedTyping()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-encrypted-typing.md), [`messages.uploadEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-encrypted-file.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
