# SUGGESTED_POST_PEER_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/suggested-post-peer-invalid/

You cannot send suggested posts to non-[monoforum](https://core.telegram.org/api/monoforum) peers.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/forward-messages.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import SuggestedPostPeerInvalid
```

Public access: `miniproto.errors.SuggestedPostPeerInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
