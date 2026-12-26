# FORUM_ENABLED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/forum-enabled/

You can't execute the specified action because the group is a [forum](https://core.telegram.org/api/forum), disable forum functionality to continue.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.convertToGigagroup()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/convert-to-gigagroup.md), [`channels.togglePreHistoryHidden()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-pre-history-hidden.md)

## Python error class

```python
from miniproto.errors import ForumEnabled
```

Public access: `miniproto.errors.ForumEnabled`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
