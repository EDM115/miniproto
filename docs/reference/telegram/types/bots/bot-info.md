---
title: "bots.botInfo"
description: "Telegram type bots.botInfo returning bots.BotInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "bots.botInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "bots"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe8a775b0"
---

## Signature

```tl
bots.botInfo#e8a775b0 name:string about:string description:string = bots.BotInfo;
```

## Result type

`bots.BotInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| name | string | — | — |  |
| about | string | — | — |  |
| description | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import BotsBotInfo
```

Public access: `miniproto.raw.types.BotsBotInfo`.

## Result family

[`bots.BotInfo`](/reference/telegram/types/results/bots-bot-info/)

## Relationships

- Result family: [`bots.BotInfo`](/reference/telegram/types/results/bots-bot-info/)
- Returned by: [`bots.getBotInfo()`](/reference/telegram/functions/bots/get-bot-info/)

[Schema sources](/reference/telegram/#provenance)
