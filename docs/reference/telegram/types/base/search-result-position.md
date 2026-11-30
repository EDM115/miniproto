---
title: "searchResultPosition"
description: "Telegram type searchResultPosition returning SearchResultsPosition."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "searchResultPosition"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x7f648b67"
---

## Signature

```tl
searchResultPosition#7f648b67 msg_id:int date:int offset:int = SearchResultsPosition;
```

## Result type

`SearchResultsPosition`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| msg_id | int | — | — |  |
| date | int | — | — |  |
| offset | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import SearchResultPosition
```

Public access: `miniproto.raw.types.SearchResultPosition`.

## Result family

[`SearchResultsPosition`](/reference/telegram/types/results/search-results-position/)

## Relationships

- Result family: [`SearchResultsPosition`](/reference/telegram/types/results/search-results-position/)
- Accepted by: [`messages.searchResultsPositions`](/reference/telegram/types/messages/search-results-positions/)

[Schema sources](/reference/telegram/#provenance)
