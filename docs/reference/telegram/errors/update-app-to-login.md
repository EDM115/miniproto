---
title: "UPDATE_APP_TO_LOGIN"
description: "Please update your client to login."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:UPDATE_APP_TO_LOGIN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Please update your client to login.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/)

## Python error class

```python
from miniproto.errors import UpdateAppToLogin
```

Public access: `miniproto.errors.UpdateAppToLogin`.

[Schema sources](/reference/telegram/#provenance)
