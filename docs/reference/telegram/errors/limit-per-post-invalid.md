---
title: "LIMIT_PER_POST_INVALID"
description: "The specified reactions_limit value is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:LIMIT_PER_POST_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified reactions_limit value is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.setChatAvailableReactions()`](/reference/telegram/functions/messages/set-chat-available-reactions/)

## Python error class

```python
from miniproto.errors import LimitPerPostInvalid
```

Public access: `miniproto.errors.LimitPerPostInvalid`.

[Schema sources](/reference/telegram/#provenance)
