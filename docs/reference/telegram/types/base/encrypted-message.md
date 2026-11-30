---
title: "encryptedMessage"
description: "Telegram type encryptedMessage returning EncryptedMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "encryptedMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xed18c118"
---

## Signature

```tl
encryptedMessage#ed18c118 random_id:long chat_id:int date:int bytes:bytes file:EncryptedFile = EncryptedMessage;
```

## Result type

`EncryptedMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| random_id | long | — | — |  |
| chat_id | int | — | — |  |
| date | int | — | — |  |
| bytes | bytes | — | — |  |
| file | EncryptedFile | — | — |  |

## Python binding

```python
from miniproto.raw.types import EncryptedMessage
```

Public access: `miniproto.raw.types.EncryptedMessage`.

## Result family

[`EncryptedMessage`](/reference/telegram/types/results/encrypted-message/)

## Relationships

- Result family: [`EncryptedMessage`](/reference/telegram/types/results/encrypted-message/)
- Related constructors: [`encryptedMessageService`](/reference/telegram/types/base/encrypted-message-service/)
- Accepted by: [`updateNewEncryptedMessage`](/reference/telegram/types/base/update-new-encrypted-message/), [`updates.difference`](/reference/telegram/types/updates/difference/), [`updates.differenceSlice`](/reference/telegram/types/updates/difference-slice/)

[Schema sources](/reference/telegram/#provenance)
