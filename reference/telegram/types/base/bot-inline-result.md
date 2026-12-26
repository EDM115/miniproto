# botInlineResult

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-result/

## Signature

```tl
botInlineResult#11965f3a flags:# id:string type:string title:flags.1?string description:flags.2?string url:flags.3?string thumb:flags.4?WebDocument content:flags.5?WebDocument send_message:BotInlineMessage = BotInlineResult;
```

## Result type

`BotInlineResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | string | — | — |  |
| type | string | — | — |  |
| title | flags.1?string | flags.1 | — |  |
| description | flags.2?string | flags.2 | — |  |
| url | flags.3?string | flags.3 | — |  |
| thumb | flags.4?WebDocument | flags.4 | — |  |
| content | flags.5?WebDocument | flags.5 | — |  |
| send_message | BotInlineMessage | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title | 1 | Controlled by `flags`; present when this bit is set. |
| description | 2 | Controlled by `flags`; present when this bit is set. |
| url | 3 | Controlled by `flags`; present when this bit is set. |
| thumb | 4 | Controlled by `flags`; present when this bit is set. |
| content | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotInlineResult
```

Public access: `miniproto.raw.types.BotInlineResult`.

## Result family

[`BotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-inline-result.md)

## Relationships

- Result family: [`BotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-inline-result.md)
- Related constructors: [`botInlineMediaResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-inline-media-result.md)
- Accepted by: [`messages.botResults`](https://edm115.github.io/miniproto/reference/telegram/types/messages/bot-results.md), [`messages.preparedInlineMessage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/prepared-inline-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
