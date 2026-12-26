# BROADCAST_FORBIDDEN

Source: https://edm115.github.io/miniproto/reference/telegram/errors/broadcast-forbidden/

Channel poll voters and reactions cannot be fetched to prevent deanonymization.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.getMessageReactionsList()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-message-reactions-list.md), [`messages.getPollVotes()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-poll-votes.md)

## Python error class

```python
from miniproto.errors import BroadcastForbidden
```

Public access: `miniproto.errors.BroadcastForbidden`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
