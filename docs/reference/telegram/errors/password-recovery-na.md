---
title: "PASSWORD_RECOVERY_NA"
description: "No email was set, can't recover password via email."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PASSWORD_RECOVERY_NA"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

No email was set, can't recover password via email.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.requestPasswordRecovery()`](/reference/telegram/functions/auth/request-password-recovery/)

## Python error class

```python
from miniproto.errors import PasswordRecoveryNa
```

Public access: `miniproto.errors.PasswordRecoveryNa`.

[Schema sources](/reference/telegram/#provenance)
