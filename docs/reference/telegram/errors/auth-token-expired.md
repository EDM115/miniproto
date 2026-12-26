---
title: "AUTH_TOKEN_EXPIRED"
description: "The authorization token has expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:AUTH_TOKEN_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The authorization token has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.acceptLoginToken()`](/reference/telegram/functions/auth/accept-login-token/), [`auth.importLoginToken()`](/reference/telegram/functions/auth/import-login-token/)

## Python error class

```python
from miniproto.errors import AuthTokenExpired
```

Public access: `miniproto.errors.AuthTokenExpired`.

[Schema sources](/reference/telegram/#provenance)
