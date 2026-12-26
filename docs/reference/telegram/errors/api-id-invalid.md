---
title: "API_ID_INVALID"
description: "API ID invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:API_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

API ID invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.exportLoginToken()`](/reference/telegram/functions/auth/export-login-token/), [`auth.importBotAuthorization()`](/reference/telegram/functions/auth/import-bot-authorization/), [`auth.importWebTokenAuthorization()`](/reference/telegram/functions/auth/import-web-token-authorization/), [`auth.initPasskeyLogin()`](/reference/telegram/functions/auth/init-passkey-login/), [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/)

## Python error class

```python
from miniproto.errors import ApiIdInvalid
```

Public access: `miniproto.errors.ApiIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
