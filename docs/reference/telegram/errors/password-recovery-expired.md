---
title: "PASSWORD_RECOVERY_EXPIRED"
description: "The recovery code has expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PASSWORD_RECOVERY_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The recovery code has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.checkRecoveryPassword()`](/reference/telegram/functions/auth/check-recovery-password/)

## Python error class

```python
from miniproto.errors import PasswordRecoveryExpired
```

Public access: `miniproto.errors.PasswordRecoveryExpired`.

[Schema sources](/reference/telegram/#provenance)
