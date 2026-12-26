---
title: "messages.historyImportParsed"
description: "Telegram type messages.historyImportParsed returning messages.HistoryImportParsed."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.historyImportParsed"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5e0fb7b9"
---

## Signature

```tl
messages.historyImportParsed#5e0fb7b9 flags:# pm:flags.0?true group:flags.1?true title:flags.2?string = messages.HistoryImportParsed;
```

## Result type

`messages.HistoryImportParsed`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| pm | flags.0?true | flags.0 | — |  |
| group | flags.1?true | flags.1 | — |  |
| title | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pm | 0 | Controlled by `flags`; present when this bit is set. |
| group | 1 | Controlled by `flags`; present when this bit is set. |
| title | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesHistoryImportParsed
```

Public access: `miniproto.raw.types.MessagesHistoryImportParsed`.

## Result family

[`messages.HistoryImportParsed`](/reference/telegram/types/results/messages-history-import-parsed/)

## Relationships

- Result family: [`messages.HistoryImportParsed`](/reference/telegram/types/results/messages-history-import-parsed/)
- Returned by: [`messages.checkHistoryImport()`](/reference/telegram/functions/messages/check-history-import/)

[Schema sources](/reference/telegram/#provenance)
