---
title: "EXPIRES_AT_INVALID"
description: "The specified `expires_at` timestamp is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:EXPIRES_AT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified `expires_at` timestamp is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.bindTempAuthKey()`](/reference/telegram/functions/auth/bind-temp-auth-key/)

## Python error class

```python
from miniproto.errors import ExpiresAtInvalid
```

Public access: `miniproto.errors.ExpiresAtInvalid`.

[Schema sources](/reference/telegram/#provenance)
