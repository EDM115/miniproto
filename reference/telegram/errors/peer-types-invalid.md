# PEER_TYPES_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/peer-types-invalid/

The passed [keyboardButtonSwitchInline](https://core.telegram.org/constructor/keyboardButtonSwitchInline).`peer_types` field is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/edit-message.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md), [`messages.setInlineBotResults()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/set-inline-bot-results.md)

## Python error class

```python
from miniproto.errors import PeerTypesInvalid
```

Public access: `miniproto.errors.PeerTypesInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
