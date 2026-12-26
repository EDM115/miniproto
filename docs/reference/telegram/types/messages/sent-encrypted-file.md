---
title: "messages.sentEncryptedFile"
description: "Telegram type messages.sentEncryptedFile returning messages.SentEncryptedMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.sentEncryptedFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9493ff32"
---

## Signature

```tl
messages.sentEncryptedFile#9493ff32 date:int file:EncryptedFile = messages.SentEncryptedMessage;
```

## Result type

`messages.SentEncryptedMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |
| file | EncryptedFile | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSentEncryptedFile
```

Public access: `miniproto.raw.types.MessagesSentEncryptedFile`.

## Result family

[`messages.SentEncryptedMessage`](/reference/telegram/types/results/messages-sent-encrypted-message/)

## Relationships

- Result family: [`messages.SentEncryptedMessage`](/reference/telegram/types/results/messages-sent-encrypted-message/)
- Related constructors: [`messages.sentEncryptedMessage`](/reference/telegram/types/messages/sent-encrypted-message/)
- Returned by: [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/)

[Schema sources](/reference/telegram/#provenance)
