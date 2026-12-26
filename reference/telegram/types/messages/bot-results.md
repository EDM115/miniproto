# messages.botResults

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/bot-results/

## Signature

```tl
messages.botResults#e021f2f6 flags:# gallery:flags.0?true query_id:long next_offset:flags.1?string switch_pm:flags.2?InlineBotSwitchPM switch_webview:flags.3?InlineBotWebView results:Vector<BotInlineResult> cache_time:int users:Vector<User> = messages.BotResults;
```

## Result type

`messages.BotResults`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| gallery | flags.0?true | flags.0 | — |  |
| query_id | long | — | — |  |
| next_offset | flags.1?string | flags.1 | — |  |
| switch_pm | flags.2?InlineBotSwitchPM | flags.2 | — |  |
| switch_webview | flags.3?InlineBotWebView | flags.3 | — |  |
| results | Vector<BotInlineResult> | — | — |  |
| cache_time | int | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| gallery | 0 | Controlled by `flags`; present when this bit is set. |
| next_offset | 1 | Controlled by `flags`; present when this bit is set. |
| switch_pm | 2 | Controlled by `flags`; present when this bit is set. |
| switch_webview | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesBotResults
```

Public access: `miniproto.raw.types.MessagesBotResults`.

## Result family

[`messages.BotResults`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-bot-results.md)

## Relationships

- Result family: [`messages.BotResults`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-bot-results.md)
- Returned by: [`messages.getInlineBotResults()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-inline-bot-results.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
