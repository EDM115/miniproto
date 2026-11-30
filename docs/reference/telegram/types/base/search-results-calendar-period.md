---
title: "searchResultsCalendarPeriod"
description: "Telegram type searchResultsCalendarPeriod returning SearchResultsCalendarPeriod."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "searchResultsCalendarPeriod"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc9b0539f"
---

## Signature

```tl
searchResultsCalendarPeriod#c9b0539f date:int min_msg_id:int max_msg_id:int count:int = SearchResultsCalendarPeriod;
```

## Result type

`SearchResultsCalendarPeriod`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |
| min_msg_id | int | — | — |  |
| max_msg_id | int | — | — |  |
| count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import SearchResultsCalendarPeriod
```

Public access: `miniproto.raw.types.SearchResultsCalendarPeriod`.

## Result family

[`SearchResultsCalendarPeriod`](/reference/telegram/types/results/search-results-calendar-period/)

## Relationships

- Result family: [`SearchResultsCalendarPeriod`](/reference/telegram/types/results/search-results-calendar-period/)
- Accepted by: [`messages.searchResultsCalendar`](/reference/telegram/types/messages/search-results-calendar/)

[Schema sources](/reference/telegram/#provenance)
