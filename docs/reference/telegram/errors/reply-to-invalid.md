---
title: "REPLY_TO_INVALID"
description: "The specified `reply_to` field is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REPLY_TO_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified `reply_to` field is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/)

## Python error class

```python
from miniproto.errors import ReplyToInvalid
```

Public access: `miniproto.errors.ReplyToInvalid`.

[Schema sources](/reference/telegram/#provenance)
