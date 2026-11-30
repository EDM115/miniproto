---
title: "messageViews"
description: "Telegram type messageViews returning MessageViews."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messageViews"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x455b853d"
---

## Signature

```tl
messageViews#455b853d flags:# views:flags.0?int forwards:flags.1?int replies:flags.2?MessageReplies = MessageViews;
```

## Result type

`MessageViews`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| views | flags.0?int | flags.0 | — |  |
| forwards | flags.1?int | flags.1 | — |  |
| replies | flags.2?MessageReplies | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| views | 0 | Controlled by `flags`; present when this bit is set. |
| forwards | 1 | Controlled by `flags`; present when this bit is set. |
| replies | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageViews
```

Public access: `miniproto.raw.types.MessageViews`.

## Result family

[`MessageViews`](/reference/telegram/types/results/message-views/)

## Relationships

- Result family: [`MessageViews`](/reference/telegram/types/results/message-views/)
- Accepted by: [`messages.messageViews`](/reference/telegram/types/messages/message-views/)

[Schema sources](/reference/telegram/#provenance)
