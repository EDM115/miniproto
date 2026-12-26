# messages.botWidgetQueryAnswer

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/bot-widget-query-answer/

## Signature

```tl
messages.botWidgetQueryAnswer#95b73023 flags:# result:flags.0?string = messages.BotWidgetQueryAnswer;
```

## Result type

`messages.BotWidgetQueryAnswer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| result | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| result | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesBotWidgetQueryAnswer
```

Public access: `miniproto.raw.types.MessagesBotWidgetQueryAnswer`.

## Result family

[`messages.BotWidgetQueryAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-bot-widget-query-answer.md)

## Relationships

- Result family: [`messages.BotWidgetQueryAnswer`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-bot-widget-query-answer.md)
- Returned by: [`bots.getProfileWidgetQueryAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-profile-widget-query-answer.md), [`messages.getBotWidgetQueryAnswer()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-widget-query-answer.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
