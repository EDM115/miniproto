---
title: "AUTH_BYTES_INVALID"
description: "The provided authorization is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:AUTH_BYTES_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided authorization is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.importAuthorization()`](/reference/telegram/functions/auth/import-authorization/), [`invokeWithLayer()`](/reference/telegram/functions/base/invoke-with-layer/)

## Python error class

```python
from miniproto.errors import AuthBytesInvalid
```

Public access: `miniproto.errors.AuthBytesInvalid`.

[Schema sources](/reference/telegram/#provenance)
