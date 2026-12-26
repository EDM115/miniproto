# messages.uploadEncryptedFile()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-encrypted-file/

## Signature

```tl
messages.uploadEncryptedFile#5057c497 peer:InputEncryptedChat file:InputEncryptedFile = EncryptedFile;
```

## Result type

`EncryptedFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputEncryptedChat | — | — |  |
| file | InputEncryptedFile | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesUploadEncryptedFile
```

Public access: `miniproto.raw.functions.MessagesUploadEncryptedFile`.

## Result family

[`EncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-file.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHAT_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/chat-id-invalid.md) | The provided chat id is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputEncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-encrypted-chat.md), [`InputEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-encrypted-file.md)
Known selected constructors: [`inputEncryptedChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-chat.md), [`inputEncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file.md), [`inputEncryptedFileBigUploaded`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-big-uploaded.md), [`inputEncryptedFileEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-empty.md), [`inputEncryptedFileUploaded`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-encrypted-file-uploaded.md)

## Returned types

[`EncryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/results/encrypted-file.md)
Known selected constructors: [`encryptedFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-file.md), [`encryptedFileEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/encrypted-file-empty.md)

## Related methods

[`messages.acceptEncryption()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/accept-encryption.md), [`messages.readEncryptedHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/read-encrypted-history.md), [`messages.reportEncryptedSpam()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/report-encrypted-spam.md), [`messages.sendEncrypted()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted.md), [`messages.sendEncryptedFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-file.md), [`messages.sendEncryptedService()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-encrypted-service.md), [`messages.setEncryptedTyping()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-encrypted-typing.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
