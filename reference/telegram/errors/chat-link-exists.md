# CHAT_LINK_EXISTS

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chat-link-exists/

The chat is public, you can't hide the history to new users.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.togglePreHistoryHidden()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/toggle-pre-history-hidden.md)

## Python error class

```python
from miniproto.errors import ChatLinkExists
```

Public access: `miniproto.errors.ChatLinkExists`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
