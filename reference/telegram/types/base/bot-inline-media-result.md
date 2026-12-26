# botInlineMediaResult

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-media-result/

## Signature

```tl
botInlineMediaResult#17db940b flags:# id:string type:string photo:flags.0?Photo document:flags.1?Document title:flags.2?string description:flags.3?string send_message:BotInlineMessage = BotInlineResult;
```

## Result type

`BotInlineResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | string | — | — |  |
| type | string | — | — |  |
| photo | flags.0?Photo | flags.0 | — |  |
| document | flags.1?Document | flags.1 | — |  |
| title | flags.2?string | flags.2 | — |  |
| description | flags.3?string | flags.3 | — |  |
| send_message | BotInlineMessage | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| photo | 0 | Controlled by `flags`; present when this bit is set. |
| document | 1 | Controlled by `flags`; present when this bit is set. |
| title | 2 | Controlled by `flags`; present when this bit is set. |
| description | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotInlineMediaResult
```

Public access: `miniproto.raw.types.BotInlineMediaResult`.

## Result family

[`BotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-inline-result.md)

## Relationships

- Result family: [`BotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-inline-result.md)
- Related constructors: [`botInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-result.md)
- Accepted by: [`messages.botResults`](https://edm115.github.io/miniproto/reference/telegram/types/messages/bot-results.md), [`messages.preparedInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/prepared-inline-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
