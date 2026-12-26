# FILTER_INCLUDE_EMPTY

Source: https://edm115.github.io/miniproto/reference/telegram/errors/filter-include-empty/

The include_peers vector of the filter is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`chatlists.joinChatlistInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/join-chatlist-invite.md), [`chatlists.joinChatlistUpdates()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/join-chatlist-updates.md), [`messages.updateDialogFilter()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/update-dialog-filter.md)

## Python error class

```python
from miniproto.errors import FilterIncludeEmpty
```

Public access: `miniproto.errors.FilterIncludeEmpty`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
