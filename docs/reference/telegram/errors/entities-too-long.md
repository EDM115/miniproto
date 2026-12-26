---
title: "ENTITIES_TOO_LONG"
description: "You provided too many styled message entities."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ENTITIES_TOO_LONG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You provided too many styled message entities.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import EntitiesTooLong
```

Public access: `miniproto.errors.EntitiesTooLong`.

[Schema sources](/reference/telegram/#provenance)
