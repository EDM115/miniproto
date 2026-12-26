---
title: "MAX_QTS_INVALID"
description: "The specified max_qts is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MAX_QTS_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified max_qts is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.receivedQueue()`](/reference/telegram/functions/messages/received-queue/)

## Python error class

```python
from miniproto.errors import MaxQtsInvalid
```

Public access: `miniproto.errors.MaxQtsInvalid`.

[Schema sources](/reference/telegram/#provenance)
