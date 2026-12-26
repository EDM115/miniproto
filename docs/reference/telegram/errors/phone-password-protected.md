---
title: "PHONE_PASSWORD_PROTECTED"
description: "This phone is password protected."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_PASSWORD_PROTECTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This phone is password protected.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/)

## Python error class

```python
from miniproto.errors import PhonePasswordProtected
```

Public access: `miniproto.errors.PhonePasswordProtected`.

[Schema sources](/reference/telegram/#provenance)
