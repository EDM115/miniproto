---
title: "TOKEN_INVALID"
description: "The provided token is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TOKEN_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided token is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.registerDevice()`](/reference/telegram/functions/account/register-device/), [`account.unregisterDevice()`](/reference/telegram/functions/account/unregister-device/)

## Python error class

```python
from miniproto.errors import TokenInvalid
```

Public access: `miniproto.errors.TokenInvalid`.

[Schema sources](/reference/telegram/#provenance)
