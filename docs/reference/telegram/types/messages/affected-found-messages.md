---
title: "messages.affectedFoundMessages"
description: "Telegram type messages.affectedFoundMessages returning messages.AffectedFoundMessages."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.affectedFoundMessages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xef8d3e6c"
---

## Signature

```tl
messages.affectedFoundMessages#ef8d3e6c pts:int pts_count:int offset:int messages:Vector<int> = messages.AffectedFoundMessages;
```

## Result type

`messages.AffectedFoundMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| pts | int | — | — |  |
| pts_count | int | — | — |  |
| offset | int | — | — |  |
| messages | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesAffectedFoundMessages
```

Public access: `miniproto.raw.types.MessagesAffectedFoundMessages`.

## Result family

[`messages.AffectedFoundMessages`](/reference/telegram/types/results/messages-affected-found-messages/)

## Relationships

- Result family: [`messages.AffectedFoundMessages`](/reference/telegram/types/results/messages-affected-found-messages/)
- Returned by: [`messages.deletePhoneCallHistory()`](/reference/telegram/functions/messages/delete-phone-call-history/)

[Schema sources](/reference/telegram/#provenance)
