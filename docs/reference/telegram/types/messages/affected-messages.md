---
title: "messages.affectedMessages"
description: "Telegram type messages.affectedMessages returning messages.AffectedMessages."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.affectedMessages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x84d19185"
---

## Signature

```tl
messages.affectedMessages#84d19185 pts:int pts_count:int = messages.AffectedMessages;
```

## Result type

`messages.AffectedMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| pts | int | — | — |  |
| pts_count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesAffectedMessages
```

Public access: `miniproto.raw.types.MessagesAffectedMessages`.

## Result family

[`messages.AffectedMessages`](/reference/telegram/types/results/messages-affected-messages/)

## Relationships

- Result family: [`messages.AffectedMessages`](/reference/telegram/types/results/messages-affected-messages/)
- Returned by: [`channels.deleteMessages()`](/reference/telegram/functions/channels/delete-messages/), [`messages.deleteMessages()`](/reference/telegram/functions/messages/delete-messages/), [`messages.readHistory()`](/reference/telegram/functions/messages/read-history/), [`messages.readMessageContents()`](/reference/telegram/functions/messages/read-message-contents/)

[Schema sources](/reference/telegram/#provenance)
