---
title: "SRP_PASSWORD_CHANGED"
description: "Password has changed."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SRP_PASSWORD_CHANGED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Password has changed.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/), [`auth.checkPassword()`](/reference/telegram/functions/auth/check-password/)

## Python error class

```python
from miniproto.errors import SrpPasswordChanged
```

Public access: `miniproto.errors.SrpPasswordChanged`.

[Schema sources](/reference/telegram/#provenance)
