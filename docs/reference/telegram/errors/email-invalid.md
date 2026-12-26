---
title: "EMAIL_INVALID"
description: "The specified email is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:EMAIL_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified email is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.sendVerifyEmailCode()`](/reference/telegram/functions/account/send-verify-email-code/), [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/), [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/)

## Python error class

```python
from miniproto.errors import EmailInvalid
```

Public access: `miniproto.errors.EmailInvalid`.

[Schema sources](/reference/telegram/#provenance)
