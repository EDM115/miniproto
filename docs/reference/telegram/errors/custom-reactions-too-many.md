---
title: "CUSTOM_REACTIONS_TOO_MANY"
description: "Too many custom reactions were specified."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CUSTOM_REACTIONS_TOO_MANY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Too many custom reactions were specified.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendReaction()`](/reference/telegram/functions/messages/send-reaction/)

## Python error class

```python
from miniproto.errors import CustomReactionsTooMany
```

Public access: `miniproto.errors.CustomReactionsTooMany`.

[Schema sources](/reference/telegram/#provenance)
