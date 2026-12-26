---
title: "dialogFilterSuggested"
description: "Telegram type dialogFilterSuggested returning DialogFilterSuggested."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "dialogFilterSuggested"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x77744d4a"
---

## Signature

```tl
dialogFilterSuggested#77744d4a filter:DialogFilter description:string = DialogFilterSuggested;
```

## Result type

`DialogFilterSuggested`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| filter | DialogFilter | — | — |  |
| description | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import DialogFilterSuggested
```

Public access: `miniproto.raw.types.DialogFilterSuggested`.

## Result family

[`DialogFilterSuggested`](/reference/telegram/types/results/dialog-filter-suggested/)

## Relationships

- Result family: [`DialogFilterSuggested`](/reference/telegram/types/results/dialog-filter-suggested/)
- Returned by: [`messages.getSuggestedDialogFilters()`](/reference/telegram/functions/messages/get-suggested-dialog-filters/)

[Schema sources](/reference/telegram/#provenance)
