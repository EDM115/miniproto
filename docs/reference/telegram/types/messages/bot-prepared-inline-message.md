---
title: "messages.botPreparedInlineMessage"
description: "Telegram type messages.botPreparedInlineMessage returning messages.BotPreparedInlineMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.botPreparedInlineMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8ecf0511"
---

## Signature

```tl
messages.botPreparedInlineMessage#8ecf0511 id:string expire_date:int = messages.BotPreparedInlineMessage;
```

## Result type

`messages.BotPreparedInlineMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| expire_date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesBotPreparedInlineMessage
```

Public access: `miniproto.raw.types.MessagesBotPreparedInlineMessage`.

## Result family

[`messages.BotPreparedInlineMessage`](/reference/telegram/types/results/messages-bot-prepared-inline-message/)

## Relationships

- Result family: [`messages.BotPreparedInlineMessage`](/reference/telegram/types/results/messages-bot-prepared-inline-message/)
- Returned by: [`messages.savePreparedInlineMessage()`](/reference/telegram/functions/messages/save-prepared-inline-message/)

[Schema sources](/reference/telegram/#provenance)
