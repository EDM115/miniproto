# TEXTDRAFT_PEER_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/textdraft-peer-invalid/

sendMessageTextDraftAction can only be used in private 1-on-1 chats.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.setTyping()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-typing.md)

## Python error class

```python
from miniproto.errors import TextdraftPeerInvalid
```

Public access: `miniproto.errors.TextdraftPeerInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
