---
title: "inputEncryptedChat"
description: "Telegram type inputEncryptedChat returning InputEncryptedChat."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputEncryptedChat"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf141b5e1"
---

## Signature

```tl
inputEncryptedChat#f141b5e1 chat_id:int access_hash:long = InputEncryptedChat;
```

## Result type

`InputEncryptedChat`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chat_id | int | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputEncryptedChat
```

Public access: `miniproto.raw.types.InputEncryptedChat`.

## Result family

[`InputEncryptedChat`](/reference/telegram/types/results/input-encrypted-chat/)

## Relationships

- Result family: [`InputEncryptedChat`](/reference/telegram/types/results/input-encrypted-chat/)
- Accepted by: [`messages.acceptEncryption()`](/reference/telegram/functions/messages/accept-encryption/), [`messages.readEncryptedHistory()`](/reference/telegram/functions/messages/read-encrypted-history/), [`messages.reportEncryptedSpam()`](/reference/telegram/functions/messages/report-encrypted-spam/), [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/), [`messages.setEncryptedTyping()`](/reference/telegram/functions/messages/set-encrypted-typing/), [`messages.uploadEncryptedFile()`](/reference/telegram/functions/messages/upload-encrypted-file/)

[Schema sources](/reference/telegram/#provenance)
