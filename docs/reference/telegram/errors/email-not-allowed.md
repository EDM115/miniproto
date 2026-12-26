---
title: "EMAIL_NOT_ALLOWED"
description: "The specified email cannot be used to complete the operation."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:EMAIL_NOT_ALLOWED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified email cannot be used to complete the operation.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.sendVerifyEmailCode()`](/reference/telegram/functions/account/send-verify-email-code/), [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/)

## Python error class

```python
from miniproto.errors import EmailNotAllowed
```

Public access: `miniproto.errors.EmailNotAllowed`.

[Schema sources](/reference/telegram/#provenance)
