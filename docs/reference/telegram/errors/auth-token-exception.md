---
title: "AUTH_TOKEN_EXCEPTION"
description: "An error occurred while importing the auth token."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:AUTH_TOKEN_EXCEPTION"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

An error occurred while importing the auth token.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.acceptLoginToken()`](/reference/telegram/functions/auth/accept-login-token/)

## Python error class

```python
from miniproto.errors import AuthTokenException
```

Public access: `miniproto.errors.AuthTokenException`.

[Schema sources](/reference/telegram/#provenance)
