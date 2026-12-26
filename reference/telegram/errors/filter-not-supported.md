# FILTER_NOT_SUPPORTED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/filter-not-supported/

The specified filter cannot be used in this context.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.deleteExportedInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/delete-exported-invite.md), [`chatlists.editExportedInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/edit-exported-invite.md), [`chatlists.exportChatlistInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/export-chatlist-invite.md), [`chatlists.getChatlistUpdates()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/get-chatlist-updates.md), [`chatlists.getLeaveChatlistSuggestions()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/get-leave-chatlist-suggestions.md), [`chatlists.hideChatlistUpdates()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/hide-chatlist-updates.md), [`messages.getSearchResultsCalendar()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-search-results-calendar.md), [`messages.searchSentMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-sent-media.md)

## Python error class

```python
from miniproto.errors import FilterNotSupported
```

Public access: `miniproto.errors.FilterNotSupported`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
