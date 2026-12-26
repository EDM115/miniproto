# messages.searchResultsCalendar

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/search-results-calendar/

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

[`messages.SearchResultsCalendar`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-search-results-calendar.md)

## Relationships

- Result family: [`messages.SearchResultsCalendar`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-search-results-calendar.md)
- Returned by: [`messages.getSearchResultsCalendar()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-search-results-calendar.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
