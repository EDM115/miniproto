# messageReactions

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-reactions/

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

[`MessageReactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-reactions.md)

## Relationships

- Result family: [`MessageReactions`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-reactions.md)
- Accepted by: [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md), [`messageService`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-service.md), [`updateMessageReactions`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-message-reactions.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
