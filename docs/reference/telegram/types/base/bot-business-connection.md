---
title: "botBusinessConnection"
description: "Telegram type botBusinessConnection returning BotBusinessConnection."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botBusinessConnection"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x8f34b2f5"
---

## Signature

```tl
botBusinessConnection#8f34b2f5 flags:# disabled:flags.1?true connection_id:string user_id:long dc_id:int date:int rights:flags.2?BusinessBotRights = BotBusinessConnection;
```

## Result type

`BotBusinessConnection`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| disabled | flags.1?true | flags.1 | — |  |
| connection_id | string | — | — |  |
| user_id | long | — | — |  |
| dc_id | int | — | — |  |
| date | int | — | — |  |
| rights | flags.2?BusinessBotRights | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| disabled | 1 | Controlled by `flags`; present when this bit is set. |
| rights | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotBusinessConnection
```

Public access: `miniproto.raw.types.BotBusinessConnection`.

## Result family

[`BotBusinessConnection`](/reference/telegram/types/results/bot-business-connection/)

## Relationships

- Result family: [`BotBusinessConnection`](/reference/telegram/types/results/bot-business-connection/)
- Accepted by: [`updateBotBusinessConnect`](/reference/telegram/types/base/update-bot-business-connect/)

[Schema sources](/reference/telegram/#provenance)
