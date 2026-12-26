# messages.searchSentMedia()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-sent-media/

## Signature

```tl
messages.searchSentMedia#107e31a0 q:string filter:MessagesFilter limit:int = messages.Messages;
```

## Result type

`messages.Messages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| q | string | — | — |  |
| filter | MessagesFilter | — | — |  |
| limit | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesSearchSentMedia
```

Public access: `miniproto.raw.functions.MessagesSearchSentMedia`.

## Result family

[`messages.Messages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-messages.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FILTER_NOT_SUPPORTED`](https://edm115.github.io/miniproto/reference/telegram/errors/filter-not-supported.md) | The specified filter cannot be used in this context. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`MessagesFilter`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-filter.md)
Known selected constructors: [`inputMessagesFilterChatPhotos`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-chat-photos.md), [`inputMessagesFilterContacts`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-contacts.md), [`inputMessagesFilterDocument`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-document.md), [`inputMessagesFilterEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-empty.md), [`inputMessagesFilterGeo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-geo.md), [`inputMessagesFilterGif`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-gif.md), [`inputMessagesFilterMusic`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-music.md), [`inputMessagesFilterMyMentions`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-my-mentions.md), [`inputMessagesFilterPhoneCalls`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-phone-calls.md), [`inputMessagesFilterPhotoVideo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-photo-video.md), [`inputMessagesFilterPhotos`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-photos.md), [`inputMessagesFilterPinned`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-pinned.md), [`inputMessagesFilterPoll`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-poll.md), [`inputMessagesFilterRoundVideo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-round-video.md), [`inputMessagesFilterRoundVoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-round-voice.md), [`inputMessagesFilterUrl`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-url.md), [`inputMessagesFilterVideo`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-video.md), [`inputMessagesFilterVoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-messages-filter-voice.md)

## Returned types

[`messages.Messages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-messages.md)
Known selected constructors: [`messages.channelMessages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/channel-messages.md), [`messages.messages`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages.md), [`messages.messagesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-not-modified.md), [`messages.messagesSlice`](https://edm115.github.io/miniproto/reference/telegram/types/messages/messages-slice.md)

## Related methods

[`channels.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/get-messages.md), [`channels.searchPosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/search-posts.md), [`messages.getHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-history.md), [`messages.getMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-messages.md), [`messages.getPersonalChannelHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-personal-channel-history.md), [`messages.getQuickReplyMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-quick-reply-messages.md), [`messages.getRecentLocations()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-recent-locations.md), [`messages.getReplies()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-replies.md), [`messages.getRichMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-rich-message.md), [`messages.getSavedHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-history.md), [`messages.getScheduledHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-scheduled-history.md), [`messages.getScheduledMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-scheduled-messages.md), [`messages.getSearchCounters()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-search-counters.md), [`messages.getSearchResultsCalendar()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-search-results-calendar.md), [`messages.getSearchResultsPositions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-search-results-positions.md), [`messages.getUnreadMentions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-unread-mentions.md), [`messages.getUnreadPollVotes()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-unread-poll-votes.md), [`messages.getUnreadReactions()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-unread-reactions.md), [`messages.search()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search.md), [`messages.searchGlobal()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-global.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
