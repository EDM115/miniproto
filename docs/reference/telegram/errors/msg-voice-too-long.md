---
title: "MSG_VOICE_TOO_LONG"
description: "The specified voice message is too long to be transcribed."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MSG_VOICE_TOO_LONG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified voice message is too long to be transcribed.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.transcribeAudio()`](/reference/telegram/functions/messages/transcribe-audio/)

## Python error class

```python
from miniproto.errors import MsgVoiceTooLong
```

Public access: `miniproto.errors.MsgVoiceTooLong`.

[Schema sources](/reference/telegram/#provenance)
