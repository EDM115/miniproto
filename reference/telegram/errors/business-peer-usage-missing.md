# BUSINESS_PEER_USAGE_MISSING

Source: https://edm115.github.io/miniproto/reference/telegram/errors/business-peer-usage-missing/

You cannot send a message to a user through a [business connection](https://core.telegram.org/api/business#connected-bots) if the user hasn't recently contacted us.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.setTyping()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-typing.md)

## Python error class

```python
from miniproto.errors import BusinessPeerUsageMissing
```

Public access: `miniproto.errors.BusinessPeerUsageMissing`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
