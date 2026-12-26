---
title: "messages.botResults"
description: "Telegram type messages.botResults returning messages.BotResults."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.botResults"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe021f2f6"
---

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

[`messages.BotResults`](/reference/telegram/types/results/messages-bot-results/)

## Relationships

- Result family: [`messages.BotResults`](/reference/telegram/types/results/messages-bot-results/)
- Returned by: [`messages.getInlineBotResults()`](/reference/telegram/functions/messages/get-inline-bot-results/)

[Schema sources](/reference/telegram/#provenance)
