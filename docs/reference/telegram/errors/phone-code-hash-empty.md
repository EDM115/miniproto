---
title: "PHONE_CODE_HASH_EMPTY"
description: "phone_code_hash is missing."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_CODE_HASH_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

phone_code_hash is missing.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.resendCode()`](/reference/telegram/functions/auth/resend-code/)

## Python error class

```python
from miniproto.errors import PhoneCodeHashEmpty
```

Public access: `miniproto.errors.PhoneCodeHashEmpty`.

[Schema sources](/reference/telegram/#provenance)
