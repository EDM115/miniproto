---
title: "FILTER_NOT_SUPPORTED"
description: "The specified filter cannot be used in this context."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:FILTER_NOT_SUPPORTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified filter cannot be used in this context.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.deleteExportedInvite()`](/reference/telegram/functions/chatlists/delete-exported-invite/), [`chatlists.editExportedInvite()`](/reference/telegram/functions/chatlists/edit-exported-invite/), [`chatlists.exportChatlistInvite()`](/reference/telegram/functions/chatlists/export-chatlist-invite/), [`chatlists.getChatlistUpdates()`](/reference/telegram/functions/chatlists/get-chatlist-updates/), [`chatlists.getLeaveChatlistSuggestions()`](/reference/telegram/functions/chatlists/get-leave-chatlist-suggestions/), [`chatlists.hideChatlistUpdates()`](/reference/telegram/functions/chatlists/hide-chatlist-updates/), [`messages.getSearchResultsCalendar()`](/reference/telegram/functions/messages/get-search-results-calendar/), [`messages.searchSentMedia()`](/reference/telegram/functions/messages/search-sent-media/)

## Python error class

```python
from miniproto.errors import FilterNotSupported
```

Public access: `miniproto.errors.FilterNotSupported`.

[Schema sources](/reference/telegram/#provenance)
