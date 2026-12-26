---
title: "AUTH_RESTART_%d"
description: "Internal error (debug info %d), please repeat the method call."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:AUTH_RESTART_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Internal error (debug info %d), please repeat the method call.

## Error details

- code: 500
- parameterized: yes
- mapped methods: [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/)

## Python error class

```python
from miniproto.errors import AuthRestartValue
```

Public access: `miniproto.errors.AuthRestartValue`.

[Schema sources](/reference/telegram/#provenance)
