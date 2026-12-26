---
title: "messages.sendEncryptedService"
description: "Telegram function messages.sendEncryptedService() returning messages.SentEncryptedMessage."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.sendEncryptedService"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x32d439a4"
---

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

[`messages.SentEncryptedMessage`](/reference/telegram/types/results/messages-sent-encrypted-message/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHAT_ID_INVALID`](/reference/telegram/errors/chat-id-invalid/) | The provided chat id is invalid. |
| 400 | [`DATA_INVALID`](/reference/telegram/errors/data-invalid/) | Encrypted data invalid. |
| 400 | [`DATA_TOO_LONG`](/reference/telegram/errors/data-too-long/) | Data too long. |
| 400 | [`ENCRYPTION_DECLINED`](/reference/telegram/errors/encryption-declined/) | The secret chat was declined. |
| 400 | [`ENCRYPTION_ID_INVALID`](/reference/telegram/errors/encryption-id-invalid/) | The provided secret chat ID is invalid. |
| 400 | [`MSG_WAIT_FAILED`](/reference/telegram/errors/msg-wait-failed/) | A waiting call returned an error. |
| 400 | [`USER_IS_BLOCKED`](/reference/telegram/errors/user-is-blocked/) | You were blocked by this user. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`USER_DELETED`](/reference/telegram/errors/user-deleted/) | You can't send this secret message because the other participant deleted their account. |
| 403 | [`USER_IS_BLOCKED`](/reference/telegram/errors/user-is-blocked-403/) | You were blocked by this user. |
| 500 | [`MSG_WAIT_FAILED`](/reference/telegram/errors/msg-wait-failed-500/) | A waiting call returned an error. |

## Accepted types

[`InputEncryptedChat`](/reference/telegram/types/results/input-encrypted-chat/)
Known selected constructors: [`inputEncryptedChat`](/reference/telegram/types/base/input-encrypted-chat/)

## Returned types

[`messages.SentEncryptedMessage`](/reference/telegram/types/results/messages-sent-encrypted-message/)
Known selected constructors: [`messages.sentEncryptedFile`](/reference/telegram/types/messages/sent-encrypted-file/), [`messages.sentEncryptedMessage`](/reference/telegram/types/messages/sent-encrypted-message/)

## Related methods

[`messages.acceptEncryption()`](/reference/telegram/functions/messages/accept-encryption/), [`messages.readEncryptedHistory()`](/reference/telegram/functions/messages/read-encrypted-history/), [`messages.reportEncryptedSpam()`](/reference/telegram/functions/messages/report-encrypted-spam/), [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.setEncryptedTyping()`](/reference/telegram/functions/messages/set-encrypted-typing/), [`messages.uploadEncryptedFile()`](/reference/telegram/functions/messages/upload-encrypted-file/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
