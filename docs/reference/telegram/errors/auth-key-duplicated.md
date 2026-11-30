---
title: "AUTH_KEY_DUPLICATED"
description: "Concurrent usage of the current session from multiple connections was detected, the current session was invalidated by the server for security reasons!"
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:AUTH_KEY_DUPLICATED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 234
schema_source: "tdlib"
---

Concurrent usage of the current session from multiple connections was detected, the current session was invalidated by the server for security reasons!

## Error details

- code: 406
- parameterized: no
- mapped methods: No methods are mapped.

## Python error class

```python
from miniproto.errors import AuthKeyDuplicated
```

Public access: `miniproto.errors.AuthKeyDuplicated`.

[Schema sources](/reference/telegram/#provenance)
