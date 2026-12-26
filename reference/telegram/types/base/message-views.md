# messageViews

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/message-views/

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

[`MessageViews`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-views.md)

## Relationships

- Result family: [`MessageViews`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-views.md)
- Accepted by: [`messages.messageViews`](https://edm115.github.io/miniproto/reference/telegram/types/messages/message-views.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
