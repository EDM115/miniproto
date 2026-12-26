---
title: "PUBLIC_KEY_INVALID"
description: "The specified e2e public key is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PUBLIC_KEY_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified e2e public key is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.joinGroupCall()`](/reference/telegram/functions/phone/join-group-call/)

## Python error class

```python
from miniproto.errors import PublicKeyInvalid
```

Public access: `miniproto.errors.PublicKeyInvalid`.

[Schema sources](/reference/telegram/#provenance)
