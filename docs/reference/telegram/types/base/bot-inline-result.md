---
title: "botInlineResult"
description: "Telegram type botInlineResult returning BotInlineResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botInlineResult"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x11965f3a"
---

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

[`BotInlineResult`](/reference/telegram/types/results/bot-inline-result/)

## Relationships

- Result family: [`BotInlineResult`](/reference/telegram/types/results/bot-inline-result/)
- Related constructors: [`botInlineMediaResult`](/reference/telegram/types/base/bot-inline-media-result/)
- Accepted by: [`messages.botResults`](/reference/telegram/types/messages/bot-results/), [`messages.preparedInlineMessage`](/reference/telegram/types/messages/prepared-inline-message/)

[Schema sources](/reference/telegram/#provenance)
