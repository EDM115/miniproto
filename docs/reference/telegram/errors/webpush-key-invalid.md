---
title: "WEBPUSH_KEY_INVALID"
description: "The specified web push elliptic curve Diffie-Hellman public key is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:WEBPUSH_KEY_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified web push elliptic curve Diffie-Hellman public key is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.registerDevice()`](/reference/telegram/functions/account/register-device/)

## Python error class

```python
from miniproto.errors import WebpushKeyInvalid
```

Public access: `miniproto.errors.WebpushKeyInvalid`.

[Schema sources](/reference/telegram/#provenance)
