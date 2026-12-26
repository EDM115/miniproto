---
title: "messages.checkedHistoryImportPeer"
description: "Telegram type messages.checkedHistoryImportPeer returning messages.CheckedHistoryImportPeer."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.checkedHistoryImportPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa24de717"
---

## Signature

```tl
messages.checkedHistoryImportPeer#a24de717 confirm_text:string = messages.CheckedHistoryImportPeer;
```

## Result type

`messages.CheckedHistoryImportPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| confirm_text | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesCheckedHistoryImportPeer
```

Public access: `miniproto.raw.types.MessagesCheckedHistoryImportPeer`.

## Result family

[`messages.CheckedHistoryImportPeer`](/reference/telegram/types/results/messages-checked-history-import-peer/)

## Relationships

- Result family: [`messages.CheckedHistoryImportPeer`](/reference/telegram/types/results/messages-checked-history-import-peer/)
- Returned by: [`messages.checkHistoryImportPeer()`](/reference/telegram/functions/messages/check-history-import-peer/)

[Schema sources](/reference/telegram/#provenance)
