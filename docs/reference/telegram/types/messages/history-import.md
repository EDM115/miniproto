---
title: "messages.historyImport"
description: "Telegram type messages.historyImport returning messages.HistoryImport."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.historyImport"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1662af0b"
---

## Signature

```tl
messages.historyImport#1662af0b id:long = messages.HistoryImport;
```

## Result type

`messages.HistoryImport`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesHistoryImport
```

Public access: `miniproto.raw.types.MessagesHistoryImport`.

## Result family

[`messages.HistoryImport`](/reference/telegram/types/results/messages-history-import/)

## Relationships

- Result family: [`messages.HistoryImport`](/reference/telegram/types/results/messages-history-import/)
- Returned by: [`messages.initHistoryImport()`](/reference/telegram/functions/messages/init-history-import/)

[Schema sources](/reference/telegram/#provenance)
