# CHAT_REVOKE_DATE_UNSUPPORTED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chat-revoke-date-unsupported/

`min_date` and `max_date` are not available for using with non-user peers.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.deleteHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-history.md)

## Python error class

```python
from miniproto.errors import ChatRevokeDateUnsupported
```

Public access: `miniproto.errors.ChatRevokeDateUnsupported`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
