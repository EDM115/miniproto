---
title: "AUTH_TOKEN_INVALID"
description: "The specified auth token is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:AUTH_TOKEN_INVALID"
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
- mapped methods: [`auth.importLoginToken()`](/reference/telegram/functions/auth/import-login-token/)

## Python error class

```python
from miniproto.errors import AuthTokenInvalid
```

Public access: `miniproto.errors.AuthTokenInvalid`.

[Schema sources](/reference/telegram/#provenance)
