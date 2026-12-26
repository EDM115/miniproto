---
title: "ID_EXPIRED"
description: "The passed prepared inline message ID has expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ID_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The passed prepared inline message ID has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getPreparedInlineMessage()`](/reference/telegram/functions/messages/get-prepared-inline-message/)

## Python error class

```python
from miniproto.errors import IdExpired
```

Public access: `miniproto.errors.IdExpired`.

[Schema sources](/reference/telegram/#provenance)
