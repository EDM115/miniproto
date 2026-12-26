---
title: "PASSWORD_REQUIRED"
description: "A [2FA password](https://core.telegram.org/api/srp) must be configured to use Telegram Passport."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PASSWORD_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A [2FA password](https://core.telegram.org/api/srp) must be configured to use Telegram Passport.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.saveSecureValue()`](/reference/telegram/functions/account/save-secure-value/)

## Python error class

```python
from miniproto.errors import PassportPasswordRequired
```

Public access: `miniproto.errors.PassportPasswordRequired`.

[Schema sources](/reference/telegram/#provenance)
