# FROZEN_METHOD_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/frozen-method-invalid/

The current account is [frozen](https://core.telegram.org/api/auth#frozen-accounts), and thus cannot execute the specified action.

## Error details

- code: 420
- parameterized: no
- mapped methods: [`channels.deleteMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/delete-messages.md), [`channels.joinChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/join-channel.md), [`channels.searchPosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/search-posts.md)

## Python error class

```python
from miniproto.errors import FrozenMethodInvalid
```

Public access: `miniproto.errors.FrozenMethodInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
