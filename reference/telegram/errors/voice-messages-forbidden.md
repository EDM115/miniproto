# VOICE_MESSAGES_FORBIDDEN

Source: https://edm115.github.io/miniproto/reference/telegram/errors/voice-messages-forbidden/

This user's privacy settings forbid you from sending voice messages.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendInlineBotResult()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-inline-bot-result.md), [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md), [`messages.uploadMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/upload-media.md)

## Python error class

```python
from miniproto.errors import VoiceMessagesForbidden
```

Public access: `miniproto.errors.VoiceMessagesForbidden`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
