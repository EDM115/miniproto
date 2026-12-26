---
title: "EMAIL_VERIFY_EXPIRED"
description: "The verification email has expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:EMAIL_VERIFY_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The verification email has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/)

## Python error class

```python
from miniproto.errors import EmailVerifyExpired
```

Public access: `miniproto.errors.EmailVerifyExpired`.

[Schema sources](/reference/telegram/#provenance)
