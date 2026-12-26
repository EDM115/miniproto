---
title: "messages.uploadEncryptedFile"
description: "Telegram function messages.uploadEncryptedFile() returning EncryptedFile."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.uploadEncryptedFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5057c497"
---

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

[`EncryptedFile`](/reference/telegram/types/results/encrypted-file/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHAT_ID_INVALID`](/reference/telegram/errors/chat-id-invalid/) | The provided chat id is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputEncryptedChat`](/reference/telegram/types/results/input-encrypted-chat/), [`InputEncryptedFile`](/reference/telegram/types/results/input-encrypted-file/)
Known selected constructors: [`inputEncryptedChat`](/reference/telegram/types/base/input-encrypted-chat/), [`inputEncryptedFile`](/reference/telegram/types/base/input-encrypted-file/), [`inputEncryptedFileBigUploaded`](/reference/telegram/types/base/input-encrypted-file-big-uploaded/), [`inputEncryptedFileEmpty`](/reference/telegram/types/base/input-encrypted-file-empty/), [`inputEncryptedFileUploaded`](/reference/telegram/types/base/input-encrypted-file-uploaded/)

## Returned types

[`EncryptedFile`](/reference/telegram/types/results/encrypted-file/)
Known selected constructors: [`encryptedFile`](/reference/telegram/types/base/encrypted-file/), [`encryptedFileEmpty`](/reference/telegram/types/base/encrypted-file-empty/)

## Related methods

[`messages.acceptEncryption()`](/reference/telegram/functions/messages/accept-encryption/), [`messages.readEncryptedHistory()`](/reference/telegram/functions/messages/read-encrypted-history/), [`messages.reportEncryptedSpam()`](/reference/telegram/functions/messages/report-encrypted-spam/), [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/), [`messages.setEncryptedTyping()`](/reference/telegram/functions/messages/set-encrypted-typing/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
