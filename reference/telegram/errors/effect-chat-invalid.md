# EFFECT_CHAT_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/effect-chat-invalid/

Message [effects](https://core.telegram.org/api/effects) can only be used in private 1-on-1 chats, but the caller tried to send a message with an effect to a group or channel.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.sendMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-message.md)

## Python error class

```python
from miniproto.errors import EffectChatInvalid
```

Public access: `miniproto.errors.EffectChatInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
