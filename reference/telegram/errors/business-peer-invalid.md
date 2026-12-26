# BUSINESS_PEER_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/business-peer-invalid/

Messages can't be set to the specified peer through the current [business connection](https://core.telegram.org/api/business#connected-bots).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.sendMultiMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-multi-media.md), [`messages.setTyping()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-typing.md), [`messages.updatePinnedMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/update-pinned-message.md)

## Python error class

```python
from miniproto.errors import BusinessPeerInvalid
```

Public access: `miniproto.errors.BusinessPeerInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
