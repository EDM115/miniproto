---
title: "messages.searchResultsPositions"
description: "Telegram type messages.searchResultsPositions returning messages.SearchResultsPositions."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.searchResultsPositions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x53b22baf"
---

## Signature

```tl
messages.searchResultsPositions#53b22baf count:int positions:Vector<SearchResultsPosition> = messages.SearchResultsPositions;
```

## Result type

`messages.SearchResultsPositions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| positions | Vector<SearchResultsPosition> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSearchResultsPositions
```

Public access: `miniproto.raw.types.MessagesSearchResultsPositions`.

## Result family

[`messages.SearchResultsPositions`](/reference/telegram/types/results/messages-search-results-positions/)

## Relationships

- Result family: [`messages.SearchResultsPositions`](/reference/telegram/types/results/messages-search-results-positions/)
- Returned by: [`messages.getSearchResultsPositions()`](/reference/telegram/functions/messages/get-search-results-positions/)

[Schema sources](/reference/telegram/#provenance)
