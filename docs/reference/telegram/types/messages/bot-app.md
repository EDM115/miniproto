---
title: "messages.botApp"
description: "Telegram type messages.botApp returning messages.BotApp."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.botApp"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xeb50adf5"
---

## Signature

```tl
messages.botApp#eb50adf5 flags:# inactive:flags.0?true request_write_access:flags.1?true has_settings:flags.2?true app:BotApp = messages.BotApp;
```

## Result type

`messages.BotApp`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| inactive | flags.0?true | flags.0 | — |  |
| request_write_access | flags.1?true | flags.1 | — |  |
| has_settings | flags.2?true | flags.2 | — |  |
| app | BotApp | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| inactive | 0 | Controlled by `flags`; present when this bit is set. |
| request_write_access | 1 | Controlled by `flags`; present when this bit is set. |
| has_settings | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesBotApp
```

Public access: `miniproto.raw.types.MessagesBotApp`.

## Result family

[`messages.BotApp`](/reference/telegram/types/results/messages-bot-app/)

## Relationships

- Result family: [`messages.BotApp`](/reference/telegram/types/results/messages-bot-app/)
- Returned by: [`messages.getBotApp()`](/reference/telegram/functions/messages/get-bot-app/)

[Schema sources](/reference/telegram/#provenance)
