---
title: "VOICE_MESSAGES_FORBIDDEN"
description: "This user's privacy settings forbid you from sending voice messages."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:VOICE_MESSAGES_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This user's privacy settings forbid you from sending voice messages.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/)

## Python error class

```python
from miniproto.errors import VoiceMessagesForbidden403
```

Public access: `miniproto.errors.VoiceMessagesForbidden403`.

[Schema sources](/reference/telegram/#provenance)
