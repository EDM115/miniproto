# inputMessagesFilterPhoneCalls

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-phone-calls/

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

[`MessagesFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-filter.md)

## Relationships

- Result family: [`MessagesFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-filter.md)
- Related constructors: [`inputMessagesFilterChatPhotos`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-chat-photos.md), [`inputMessagesFilterContacts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-contacts.md), [`inputMessagesFilterDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-document.md), [`inputMessagesFilterEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-empty.md), [`inputMessagesFilterGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-geo.md), [`inputMessagesFilterGif`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-gif.md), [`inputMessagesFilterMusic`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-music.md), [`inputMessagesFilterMyMentions`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-my-mentions.md), [`inputMessagesFilterPhotoVideo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-photo-video.md), [`inputMessagesFilterPhotos`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-photos.md), [`inputMessagesFilterPinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-pinned.md), [`inputMessagesFilterPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-poll.md), [`inputMessagesFilterRoundVideo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-round-video.md), [`inputMessagesFilterRoundVoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-round-voice.md), [`inputMessagesFilterUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-url.md), [`inputMessagesFilterVideo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-video.md), [`inputMessagesFilterVoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-voice.md)
- Accepted by: [`messages.getSearchCounters()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-search-counters.md), [`messages.getSearchResultsCalendar()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-search-results-calendar.md), [`messages.getSearchResultsPositions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-search-results-positions.md), [`messages.search()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search.md), [`messages.searchGlobal()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-global.md), [`messages.searchSentMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-sent-media.md), [`messages.searchCounter`](https://edm115.github.io/miniproto/reference/telegram/types/messages/search-counter.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
