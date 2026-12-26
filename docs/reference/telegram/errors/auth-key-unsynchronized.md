---
title: "AUTH_KEY_UNSYNCHRONIZED"
description: "Internal error, please repeat the method call."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:AUTH_KEY_UNSYNCHRONIZED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Internal error, please repeat the method call.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/)

## Python error class

```python
from miniproto.errors import AuthKeyUnsynchronized
```

Public access: `miniproto.errors.AuthKeyUnsynchronized`.

[Schema sources](/reference/telegram/#provenance)
