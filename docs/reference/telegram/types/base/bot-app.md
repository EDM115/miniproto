---
title: "botApp"
description: "Telegram type botApp returning BotApp."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botApp"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x95fcd1d6"
---

## Signature

```tl
botApp#95fcd1d6 flags:# id:long access_hash:long short_name:string title:string description:string photo:Photo document:flags.0?Document hash:long = BotApp;
```

## Result type

`BotApp`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| short_name | string | — | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| photo | Photo | — | — |  |
| document | flags.0?Document | flags.0 | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| document | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotApp
```

Public access: `miniproto.raw.types.BotApp`.

## Result family

[`BotApp`](/reference/telegram/types/results/bot-app/)

## Relationships

- Result family: [`BotApp`](/reference/telegram/types/results/bot-app/)
- Related constructors: [`botAppNotModified`](/reference/telegram/types/base/bot-app-not-modified/)
- Accepted by: [`messageActionBotAllowed`](/reference/telegram/types/base/message-action-bot-allowed/), [`messages.botApp`](/reference/telegram/types/messages/bot-app/)

[Schema sources](/reference/telegram/#provenance)
