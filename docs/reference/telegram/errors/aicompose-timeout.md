---
title: "AICOMPOSE_TIMEOUT"
description: "A timeout occurred while composing the message."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:AICOMPOSE_TIMEOUT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A timeout occurred while composing the message.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`messages.composeMessageWithAI()`](/reference/telegram/functions/messages/compose-message-with-ai/)

## Python error class

```python
from miniproto.errors import AicomposeTimeout
```

Public access: `miniproto.errors.AicomposeTimeout`.

[Schema sources](/reference/telegram/#provenance)
