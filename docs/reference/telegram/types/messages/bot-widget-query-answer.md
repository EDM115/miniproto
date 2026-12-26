---
title: "messages.botWidgetQueryAnswer"
description: "Telegram type messages.botWidgetQueryAnswer returning messages.BotWidgetQueryAnswer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.botWidgetQueryAnswer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x95b73023"
---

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

[`messages.BotWidgetQueryAnswer`](/reference/telegram/types/results/messages-bot-widget-query-answer/)

## Relationships

- Result family: [`messages.BotWidgetQueryAnswer`](/reference/telegram/types/results/messages-bot-widget-query-answer/)
- Returned by: [`bots.getProfileWidgetQueryAnswer()`](/reference/telegram/functions/bots/get-profile-widget-query-answer/), [`messages.getBotWidgetQueryAnswer()`](/reference/telegram/functions/messages/get-bot-widget-query-answer/)

[Schema sources](/reference/telegram/#provenance)
