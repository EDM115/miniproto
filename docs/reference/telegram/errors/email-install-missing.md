---
title: "EMAIL_INSTALL_MISSING"
description: "Attempting to send a code to the recovery email, but no email is configured."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:EMAIL_INSTALL_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Attempting to send a code to the recovery email, but no email is configured.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.resendCode()`](/reference/telegram/functions/auth/resend-code/), [`auth.resetLoginEmail()`](/reference/telegram/functions/auth/reset-login-email/)

## Python error class

```python
from miniproto.errors import EmailInstallMissing
```

Public access: `miniproto.errors.EmailInstallMissing`.

[Schema sources](/reference/telegram/#provenance)
