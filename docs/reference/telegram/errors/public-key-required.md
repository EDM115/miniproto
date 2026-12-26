---
title: "PUBLIC_KEY_REQUIRED"
description: "A public key is required."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PUBLIC_KEY_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

A public key is required.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.acceptAuthorization()`](/reference/telegram/functions/account/accept-authorization/), [`account.getAuthorizationForm()`](/reference/telegram/functions/account/get-authorization-form/)

## Python error class

```python
from miniproto.errors import PublicKeyRequired
```

Public access: `miniproto.errors.PublicKeyRequired`.

[Schema sources](/reference/telegram/#provenance)
