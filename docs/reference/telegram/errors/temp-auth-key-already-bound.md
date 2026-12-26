---
title: "TEMP_AUTH_KEY_ALREADY_BOUND"
description: "The passed temporary key is already bound to another **perm_auth_key_id**."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TEMP_AUTH_KEY_ALREADY_BOUND"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The passed temporary key is already bound to another **perm_auth_key_id**.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.bindTempAuthKey()`](/reference/telegram/functions/auth/bind-temp-auth-key/)

## Python error class

```python
from miniproto.errors import TempAuthKeyAlreadyBound
```

Public access: `miniproto.errors.TempAuthKeyAlreadyBound`.

[Schema sources](/reference/telegram/#provenance)
