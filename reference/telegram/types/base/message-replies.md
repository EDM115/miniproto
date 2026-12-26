# messageReplies

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-replies/

## Signature

```tl
messageReplies#83d60fc2 flags:# comments:flags.0?true replies:int replies_pts:int recent_repliers:flags.1?Vector<Peer> channel_id:flags.0?long max_id:flags.2?int read_max_id:flags.3?int = MessageReplies;
```

## Result type

`MessageReplies`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| comments | flags.0?true | flags.0 | — |  |
| replies | int | — | — |  |
| replies_pts | int | — | — |  |
| recent_repliers | flags.1?Vector<Peer> | flags.1 | — |  |
| channel_id | flags.0?long | flags.0 | — |  |
| max_id | flags.2?int | flags.2 | — |  |
| read_max_id | flags.3?int | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| comments | 0 | Controlled by `flags`; present when this bit is set. |
| recent_repliers | 1 | Controlled by `flags`; present when this bit is set. |
| channel_id | 0 | Controlled by `flags`; present when this bit is set. |
| max_id | 2 | Controlled by `flags`; present when this bit is set. |
| read_max_id | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessageReplies
```

Public access: `miniproto.raw.types.MessageReplies`.

## Result family

[`MessageReplies`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-replies.md)

## Relationships

- Result family: [`MessageReplies`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-replies.md)
- Accepted by: [`message`](https://edm115.github.io/miniproto/reference/telegram/types/base/message.md), [`messageViews`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-views.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
