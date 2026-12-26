---
title: "messages.messageEditData"
description: "Telegram type messages.messageEditData returning messages.MessageEditData."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.messageEditData"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x26b5dde6"
---

## Signature

```tl
messages.messageEditData#26b5dde6 flags:# caption:flags.0?true = messages.MessageEditData;
```

## Result type

`messages.MessageEditData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| caption | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| caption | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesMessageEditData
```

Public access: `miniproto.raw.types.MessagesMessageEditData`.

## Result family

[`messages.MessageEditData`](/reference/telegram/types/results/messages-message-edit-data/)

## Relationships

- Result family: [`messages.MessageEditData`](/reference/telegram/types/results/messages-message-edit-data/)
- Returned by: [`messages.getMessageEditData()`](/reference/telegram/functions/messages/get-message-edit-data/)

[Schema sources](/reference/telegram/#provenance)
