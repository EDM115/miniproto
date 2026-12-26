---
title: "messages.sentEncryptedMessage"
description: "Telegram type messages.sentEncryptedMessage returning messages.SentEncryptedMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.sentEncryptedMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x560f8935"
---

## Signature

```tl
messages.sentEncryptedMessage#560f8935 date:int = messages.SentEncryptedMessage;
```

## Result type

`messages.SentEncryptedMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSentEncryptedMessage
```

Public access: `miniproto.raw.types.MessagesSentEncryptedMessage`.

## Result family

[`messages.SentEncryptedMessage`](/reference/telegram/types/results/messages-sent-encrypted-message/)

## Relationships

- Result family: [`messages.SentEncryptedMessage`](/reference/telegram/types/results/messages-sent-encrypted-message/)
- Related constructors: [`messages.sentEncryptedFile`](/reference/telegram/types/messages/sent-encrypted-file/)
- Returned by: [`messages.sendEncrypted()`](/reference/telegram/functions/messages/send-encrypted/), [`messages.sendEncryptedFile()`](/reference/telegram/functions/messages/send-encrypted-file/), [`messages.sendEncryptedService()`](/reference/telegram/functions/messages/send-encrypted-service/)

[Schema sources](/reference/telegram/#provenance)
