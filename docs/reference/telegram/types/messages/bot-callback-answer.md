---
title: "messages.botCallbackAnswer"
description: "Telegram type messages.botCallbackAnswer returning messages.BotCallbackAnswer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.botCallbackAnswer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x36585ea4"
---

## Signature

```tl
messages.botCallbackAnswer#36585ea4 flags:# alert:flags.1?true has_url:flags.3?true native_ui:flags.4?true message:flags.0?string url:flags.2?string cache_time:int = messages.BotCallbackAnswer;
```

## Result type

`messages.BotCallbackAnswer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| alert | flags.1?true | flags.1 | — |  |
| has_url | flags.3?true | flags.3 | — |  |
| native_ui | flags.4?true | flags.4 | — |  |
| message | flags.0?string | flags.0 | — |  |
| url | flags.2?string | flags.2 | — |  |
| cache_time | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| alert | 1 | Controlled by `flags`; present when this bit is set. |
| has_url | 3 | Controlled by `flags`; present when this bit is set. |
| native_ui | 4 | Controlled by `flags`; present when this bit is set. |
| message | 0 | Controlled by `flags`; present when this bit is set. |
| url | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesBotCallbackAnswer
```

Public access: `miniproto.raw.types.MessagesBotCallbackAnswer`.

## Result family

[`messages.BotCallbackAnswer`](/reference/telegram/types/results/messages-bot-callback-answer/)

## Relationships

- Result family: [`messages.BotCallbackAnswer`](/reference/telegram/types/results/messages-bot-callback-answer/)
- Returned by: [`ephemeral.getCallbackAnswer()`](/reference/telegram/functions/ephemeral/get-callback-answer/), [`messages.getBotCallbackAnswer()`](/reference/telegram/functions/messages/get-bot-callback-answer/)

[Schema sources](/reference/telegram/#provenance)
