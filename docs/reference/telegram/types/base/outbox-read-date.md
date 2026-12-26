---
title: "outboxReadDate"
description: "Telegram type outboxReadDate returning OutboxReadDate."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "outboxReadDate"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3bb842ac"
---

## Signature

```tl
outboxReadDate#3bb842ac date:int = OutboxReadDate;
```

## Result type

`OutboxReadDate`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import OutboxReadDate
```

Public access: `miniproto.raw.types.OutboxReadDate`.

## Result family

[`OutboxReadDate`](/reference/telegram/types/results/outbox-read-date/)

## Relationships

- Result family: [`OutboxReadDate`](/reference/telegram/types/results/outbox-read-date/)
- Returned by: [`messages.getOutboxReadDate()`](/reference/telegram/functions/messages/get-outbox-read-date/)

[Schema sources](/reference/telegram/#provenance)
