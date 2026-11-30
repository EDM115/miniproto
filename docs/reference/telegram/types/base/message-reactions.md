---
title: "messageReactions"
description: "Telegram type messageReactions returning MessageReactions."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messageReactions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x0a339f0b"
---

## Signature

```tl
messageReactions#0a339f0b flags:# min:flags.0?true can_see_list:flags.2?true reactions_as_tags:flags.3?true results:Vector<ReactionCount> recent_reactions:flags.1?Vector<MessagePeerReaction> top_reactors:flags.4?Vector<MessageReactor> = MessageReactions;
```

## Result type

`MessageReactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| min | flags.0?true | flags.0 | — |  |
| can_see_list | flags.2?true | flags.2 | — |  |
| reactions_as_tags | flags.3?true | flags.3 | — |  |
| results | Vector<ReactionCount> | — | — |  |
| recent_reactions | flags.1?Vector<MessagePeerReaction> | flags.1 | — |  |
| top_reactors | flags.4?Vector<MessageReactor> | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| min | 0 | Controlled by `flags`; present when this bit is set. |
| can_see_list | 2 | Controlled by `flags`; present when this bit is set. |
| reactions_as_tags | 3 | Controlled by `flags`; present when this bit is set. |
| recent_reactions | 1 | Controlled by `flags`; present when this bit is set. |
| top_reactors | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageReactions
```

Public access: `miniproto.raw.types.MessageReactions`.

## Result family

[`MessageReactions`](/reference/telegram/types/results/message-reactions/)

## Relationships

- Result family: [`MessageReactions`](/reference/telegram/types/results/message-reactions/)
- Accepted by: [`message`](/reference/telegram/types/base/message/), [`messageService`](/reference/telegram/types/base/message-service/), [`updateMessageReactions`](/reference/telegram/types/base/update-message-reactions/)

[Schema sources](/reference/telegram/#provenance)
