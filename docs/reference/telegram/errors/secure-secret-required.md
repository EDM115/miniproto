---
title: "SECURE_SECRET_REQUIRED"
description: "A secure secret is required."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SECURE_SECRET_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A secure secret is required.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.saveSecureValue()`](/reference/telegram/functions/account/save-secure-value/)

## Python error class

```python
from miniproto.errors import SecureSecretRequired
```

Public access: `miniproto.errors.SecureSecretRequired`.

[Schema sources](/reference/telegram/#provenance)
