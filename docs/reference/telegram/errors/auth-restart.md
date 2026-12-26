---
title: "AUTH_RESTART"
description: "Restart the authorization process."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "500:AUTH_RESTART"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Restart the authorization process.

## Error details

- code: 500
- parameterized: no
- mapped methods: [`auth.exportLoginToken()`](/reference/telegram/functions/auth/export-login-token/), [`auth.finishPasskeyLogin()`](/reference/telegram/functions/auth/finish-passkey-login/), [`auth.initPasskeyLogin()`](/reference/telegram/functions/auth/init-passkey-login/), [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/)

## Python error class

```python
from miniproto.errors import AuthRestart
```

Public access: `miniproto.errors.AuthRestart`.

[Schema sources](/reference/telegram/#provenance)
