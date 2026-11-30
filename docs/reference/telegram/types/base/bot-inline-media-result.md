---
title: "botInlineMediaResult"
description: "Telegram type botInlineMediaResult returning BotInlineResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botInlineMediaResult"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x17db940b"
---

## Signature

```tl
botInlineMediaResult#17db940b flags:# id:string type:string photo:flags.0?Photo document:flags.1?Document title:flags.2?string description:flags.3?string send_message:BotInlineMessage = BotInlineResult;
```

## Result type

`BotInlineResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | string | — | — |  |
| type | string | — | — |  |
| photo | flags.0?Photo | flags.0 | — |  |
| document | flags.1?Document | flags.1 | — |  |
| title | flags.2?string | flags.2 | — |  |
| description | flags.3?string | flags.3 | — |  |
| send_message | BotInlineMessage | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| photo | 0 | Controlled by `flags`; present when this bit is set. |
| document | 1 | Controlled by `flags`; present when this bit is set. |
| title | 2 | Controlled by `flags`; present when this bit is set. |
| description | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotInlineMediaResult
```

Public access: `miniproto.raw.types.BotInlineMediaResult`.

## Result family

[`BotInlineResult`](/reference/telegram/types/results/bot-inline-result/)

## Relationships

- Result family: [`BotInlineResult`](/reference/telegram/types/results/bot-inline-result/)
- Related constructors: [`botInlineResult`](/reference/telegram/types/base/bot-inline-result/)
- Accepted by: [`messages.botResults`](/reference/telegram/types/messages/bot-results/), [`messages.preparedInlineMessage`](/reference/telegram/types/messages/prepared-inline-message/)

[Schema sources](/reference/telegram/#provenance)
