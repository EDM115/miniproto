---
title: "EMAIL_HASH_EXPIRED"
description: "Email hash expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:EMAIL_HASH_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Email hash expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.cancelPasswordEmail()`](/reference/telegram/functions/account/cancel-password-email/), [`account.confirmPasswordEmail()`](/reference/telegram/functions/account/confirm-password-email/), [`account.resendPasswordEmail()`](/reference/telegram/functions/account/resend-password-email/)

## Python error class

```python
from miniproto.errors import EmailHashExpired
```

Public access: `miniproto.errors.EmailHashExpired`.

[Schema sources](/reference/telegram/#provenance)
