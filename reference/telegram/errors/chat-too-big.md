# CHAT_TOO_BIG

Source: https://edm115.github.io/miniproto/reference/telegram/errors/chat-too-big/

This method is not available for groups with more than `chat_read_mark_size_threshold` members, [see client configuration &raquo;](https://core.telegram.org/api/config#client-configuration).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getMessageReadParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-message-read-participants.md), `messages.getMessagesReadParticipants` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import ChatTooBig
```

Public access: `miniproto.errors.ChatTooBig`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
