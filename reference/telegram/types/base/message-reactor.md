# messageReactor

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-reactor/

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

[`MessageReactor`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-reactor.md)

## Relationships

- Result family: [`MessageReactor`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-reactor.md)
- Accepted by: [`messageReactions`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-reactions.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
