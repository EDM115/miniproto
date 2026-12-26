---
title: "VOICE_MESSAGES_FORBIDDEN"
description: "This user's privacy settings forbid you from sending voice messages."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:VOICE_MESSAGES_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This user's privacy settings forbid you from sending voice messages.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.uploadMedia()`](/reference/telegram/functions/messages/upload-media/)

## Python error class

```python
from miniproto.errors import VoiceMessagesForbidden
```

Public access: `miniproto.errors.VoiceMessagesForbidden`.

[Schema sources](/reference/telegram/#provenance)
