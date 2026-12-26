---
title: "messages.acceptEncryption"
description: "Telegram function messages.acceptEncryption() returning EncryptedChat."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.acceptEncryption"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3dbc0415"
---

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

[`EncryptedChat`](/reference/telegram/types/results/encrypted-chat/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHAT_ID_INVALID`](/reference/telegram/errors/chat-id-invalid/) | The provided chat id is invalid. |
| 400 | [`ENCRYPTION_ALREADY_ACCEPTED`](/reference/telegram/errors/encryption-already-accepted/) | Secret chat already accepted. |
| 400 | [`ENCRYPTION_ALREADY_DECLINED`](/reference/telegram/errors/encryption-already-declined/) | The secret chat was already declined. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputEncryptedChat`](/reference/telegram/types/results/input-encrypted-chat/)
Known selected constructors: [`inputEncryptedChat`](/reference/telegram/types/base/input-encrypted-chat/)

## Returned types

[`EncryptedChat`](/reference/telegram/types/results/encrypted-chat/)
Known selected constructors: [`encryptedChat`](/reference/telegram/types/base/encrypted-chat/), [`encryptedChatDiscarded`](/reference/telegram/types/base/encrypted-chat-discarded/), [`encryptedChatEmpty`](/reference/telegram/types/base/encrypted-chat-empty/), [`encryptedChatRequested`](/reference/telegram/types/base/encrypted-chat-requested/), [`encryptedChatWaiting`](/reference/telegram/types/base/encrypted-chat-waiting/)

## Related methods

[`messages.readEncryptedHistory()`](/reference/telegram/functions/messages/read-encrypted-history/), [`messages.reportEncryptedSpam()`](/reference/telegram/functions/messages/report-encrypted-spam/), [`messages.requestEncryption()`](/reference/telegram/functions/messages/request-encryption/), [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/), [`messages.setEncryptedTyping()`](/reference/telegram/functions/messages/set-encrypted-typing/), [`messages.uploadEncryptedFile()`](/reference/telegram/functions/messages/upload-encrypted-file/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
