---
title: "messages.searchResultsCalendar"
description: "Telegram type messages.searchResultsCalendar returning messages.SearchResultsCalendar."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.searchResultsCalendar"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x147ee23c"
---

## Signature

```tl
messages.searchResultsCalendar#147ee23c flags:# inexact:flags.0?true count:int min_date:int min_msg_id:int offset_id_offset:flags.1?int periods:Vector<SearchResultsCalendarPeriod> messages:Vector<Message> chats:Vector<Chat> users:Vector<User> = messages.SearchResultsCalendar;
```

## Result type

`messages.SearchResultsCalendar`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| inexact | flags.0?true | flags.0 | — |  |
| count | int | — | — |  |
| min_date | int | — | — |  |
| min_msg_id | int | — | — |  |
| offset_id_offset | flags.1?int | flags.1 | — |  |
| periods | Vector<SearchResultsCalendarPeriod> | — | — |  |
| messages | Vector<Message> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| inexact | 0 | Controlled by `flags`; present when this bit is set. |
| offset_id_offset | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesSearchResultsCalendar
```

Public access: `miniproto.raw.types.MessagesSearchResultsCalendar`.

## Result family

[`messages.SearchResultsCalendar`](/reference/telegram/types/results/messages-search-results-calendar/)

## Relationships

- Result family: [`messages.SearchResultsCalendar`](/reference/telegram/types/results/messages-search-results-calendar/)
- Returned by: [`messages.getSearchResultsCalendar()`](/reference/telegram/functions/messages/get-search-results-calendar/)

[Schema sources](/reference/telegram/#provenance)
