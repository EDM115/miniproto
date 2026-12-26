---
title: "WEBPUSH_AUTH_INVALID"
description: "The specified web push authentication secret is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:WEBPUSH_AUTH_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified web push authentication secret is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.registerDevice()`](/reference/telegram/functions/account/register-device/)

## Python error class

```python
from miniproto.errors import WebpushAuthInvalid
```

Public access: `miniproto.errors.WebpushAuthInvalid`.

[Schema sources](/reference/telegram/#provenance)
