---
title: "encryptedMessageService"
description: "Telegram type encryptedMessageService returning EncryptedMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "encryptedMessageService"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x23734b06"
---

## Signature

```tl
encryptedMessageService#23734b06 random_id:long chat_id:int date:int bytes:bytes = EncryptedMessage;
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

## Python binding

```python
from miniproto.raw.types import EncryptedMessageService
```

Public access: `miniproto.raw.types.EncryptedMessageService`.

## Result family

[`EncryptedMessage`](/reference/telegram/types/results/encrypted-message/)

## Relationships

- Result family: [`EncryptedMessage`](/reference/telegram/types/results/encrypted-message/)
- Related constructors: [`encryptedMessage`](/reference/telegram/types/base/encrypted-message/)
- Accepted by: [`updateNewEncryptedMessage`](/reference/telegram/types/base/update-new-encrypted-message/), [`updates.difference`](/reference/telegram/types/updates/difference/), [`updates.differenceSlice`](/reference/telegram/types/updates/difference-slice/)

[Schema sources](/reference/telegram/#provenance)
