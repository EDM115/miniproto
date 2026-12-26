---
title: "MESSAGE_REQUIRED"
description: "A non-empty list of IDs must be passed to `id`."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MESSAGE_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A non-empty list of IDs must be passed to `id`.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.report()`](/reference/telegram/functions/messages/report/)

## Python error class

```python
from miniproto.errors import MessageRequired
```

Public access: `miniproto.errors.MessageRequired`.

[Schema sources](/reference/telegram/#provenance)
