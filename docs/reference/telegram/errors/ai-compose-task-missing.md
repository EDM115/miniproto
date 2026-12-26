---
title: "AI_COMPOSE_TASK_MISSING"
description: "No AI task was specified. The caller must provide at least one of: proofread, translate (with a target language), tone, or emojify."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:AI_COMPOSE_TASK_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

No AI task was specified. The caller must provide at least one of: proofread, translate (with a target language), tone, or emojify.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.composeMessageWithAI()`](/reference/telegram/functions/messages/compose-message-with-ai/)

## Python error class

```python
from miniproto.errors import AiComposeTaskMissing
```

Public access: `miniproto.errors.AiComposeTaskMissing`.

[Schema sources](/reference/telegram/#provenance)
