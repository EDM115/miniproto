---
title: "AUTH_TOKEN_INVALIDX"
description: "The specified auth token is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:AUTH_TOKEN_INVALIDX"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified auth token is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.acceptLoginToken()`](/reference/telegram/functions/auth/accept-login-token/), [`auth.importLoginToken()`](/reference/telegram/functions/auth/import-login-token/)

## Python error class

```python
from miniproto.errors import AuthTokenInvalidx
```

Public access: `miniproto.errors.AuthTokenInvalidx`.

[Schema sources](/reference/telegram/#provenance)
