---
title: "messageReactor"
description: "Telegram type messageReactor returning MessageReactor."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messageReactor"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x4ba3a95a"
---

## Signature

```tl
messageReactor#4ba3a95a flags:# top:flags.0?true my:flags.1?true anonymous:flags.2?true peer_id:flags.3?Peer count:int = MessageReactor;
```

## Result type

`MessageReactor`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| top | flags.0?true | flags.0 | — |  |
| my | flags.1?true | flags.1 | — |  |
| anonymous | flags.2?true | flags.2 | — |  |
| peer_id | flags.3?Peer | flags.3 | — |  |
| count | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| top | 0 | Controlled by `flags`; present when this bit is set. |
| my | 1 | Controlled by `flags`; present when this bit is set. |
| anonymous | 2 | Controlled by `flags`; present when this bit is set. |
| peer_id | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageReactor
```

Public access: `miniproto.raw.types.MessageReactor`.

## Result family

[`MessageReactor`](/reference/telegram/types/results/message-reactor/)

## Relationships

- Result family: [`MessageReactor`](/reference/telegram/types/results/message-reactor/)
- Accepted by: [`messageReactions`](/reference/telegram/types/base/message-reactions/)

[Schema sources](/reference/telegram/#provenance)
