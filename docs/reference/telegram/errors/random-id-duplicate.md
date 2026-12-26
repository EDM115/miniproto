---
title: "RANDOM_ID_DUPLICATE"
description: "You provided a random ID that was already used."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:RANDOM_ID_DUPLICATE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You provided a random ID that was already used.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.requestEncryption()`](/reference/telegram/functions/messages/request-encryption/)

## Python error class

```python
from miniproto.errors import RandomIdDuplicate
```

Public access: `miniproto.errors.RandomIdDuplicate`.

[Schema sources](/reference/telegram/#provenance)
