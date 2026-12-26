---
title: "MSG_VOICE_MISSING"
description: "The specified message is not a voice message."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MSG_VOICE_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified message is not a voice message.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.transcribeAudio()`](/reference/telegram/functions/messages/transcribe-audio/)

## Python error class

```python
from miniproto.errors import MsgVoiceMissing
```

Public access: `miniproto.errors.MsgVoiceMissing`.

[Schema sources](/reference/telegram/#provenance)
