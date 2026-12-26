---
title: "SEND_MESSAGE_TYPE_INVALID"
description: "The message type is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SEND_MESSAGE_TYPE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The message type is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

## Python error class

```python
from miniproto.errors import SendMessageTypeInvalid
```

Public access: `miniproto.errors.SendMessageTypeInvalid`.

[Schema sources](/reference/telegram/#provenance)
