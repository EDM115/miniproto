---
title: "inputMessagesFilterPhoneCalls"
description: "Telegram type inputMessagesFilterPhoneCalls returning MessagesFilter."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputMessagesFilterPhoneCalls"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x80c99768"
---

## Signature

```tl
inputMessagesFilterPhoneCalls#80c99768 flags:# missed:flags.0?true = MessagesFilter;
```

## Result type

`MessagesFilter`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| missed | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| missed | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputMessagesFilterPhoneCalls
```

Public access: `miniproto.raw.types.InputMessagesFilterPhoneCalls`.

## Result family

[`MessagesFilter`](/reference/telegram/types/results/messages-filter/)

## Relationships

- Result family: [`MessagesFilter`](/reference/telegram/types/results/messages-filter/)
- Related constructors: [`inputMessagesFilterChatPhotos`](/reference/telegram/types/base/input-messages-filter-chat-photos/), [`inputMessagesFilterContacts`](/reference/telegram/types/base/input-messages-filter-contacts/), [`inputMessagesFilterDocument`](/reference/telegram/types/base/input-messages-filter-document/), [`inputMessagesFilterEmpty`](/reference/telegram/types/base/input-messages-filter-empty/), [`inputMessagesFilterGeo`](/reference/telegram/types/base/input-messages-filter-geo/), [`inputMessagesFilterGif`](/reference/telegram/types/base/input-messages-filter-gif/), [`inputMessagesFilterMusic`](/reference/telegram/types/base/input-messages-filter-music/), [`inputMessagesFilterMyMentions`](/reference/telegram/types/base/input-messages-filter-my-mentions/), [`inputMessagesFilterPhotoVideo`](/reference/telegram/types/base/input-messages-filter-photo-video/), [`inputMessagesFilterPhotos`](/reference/telegram/types/base/input-messages-filter-photos/), [`inputMessagesFilterPinned`](/reference/telegram/types/base/input-messages-filter-pinned/), [`inputMessagesFilterPoll`](/reference/telegram/types/base/input-messages-filter-poll/), [`inputMessagesFilterRoundVideo`](/reference/telegram/types/base/input-messages-filter-round-video/), [`inputMessagesFilterRoundVoice`](/reference/telegram/types/base/input-messages-filter-round-voice/), [`inputMessagesFilterUrl`](/reference/telegram/types/base/input-messages-filter-url/), [`inputMessagesFilterVideo`](/reference/telegram/types/base/input-messages-filter-video/), [`inputMessagesFilterVoice`](/reference/telegram/types/base/input-messages-filter-voice/)
- Accepted by: [`messages.getSearchCounters()`](/reference/telegram/functions/messages/get-search-counters/), [`messages.getSearchResultsCalendar()`](/reference/telegram/functions/messages/get-search-results-calendar/), [`messages.getSearchResultsPositions()`](/reference/telegram/functions/messages/get-search-results-positions/), [`messages.search()`](/reference/telegram/functions/messages/search/), [`messages.searchGlobal()`](/reference/telegram/functions/messages/search-global/), [`messages.searchSentMedia()`](/reference/telegram/functions/messages/search-sent-media/), [`messages.searchCounter`](/reference/telegram/types/messages/search-counter/)

[Schema sources](/reference/telegram/#provenance)
