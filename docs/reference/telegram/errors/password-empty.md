---
title: "PASSWORD_EMPTY"
description: "The provided password is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PASSWORD_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided password is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.resetPassword()`](/reference/telegram/functions/account/reset-password/), [`auth.requestPasswordRecovery()`](/reference/telegram/functions/auth/request-password-recovery/)

## Python error class

```python
from miniproto.errors import PasswordEmpty
```

Public access: `miniproto.errors.PasswordEmpty`.

[Schema sources](/reference/telegram/#provenance)
