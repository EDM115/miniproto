---
title: "TEMP_AUTH_KEY_EMPTY"
description: "No temporary auth key provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TEMP_AUTH_KEY_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

No temporary auth key provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.bindTempAuthKey()`](/reference/telegram/functions/auth/bind-temp-auth-key/)

## Python error class

```python
from miniproto.errors import TempAuthKeyEmpty
```

Public access: `miniproto.errors.TempAuthKeyEmpty`.

[Schema sources](/reference/telegram/#provenance)
