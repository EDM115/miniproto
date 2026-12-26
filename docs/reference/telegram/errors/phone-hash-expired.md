---
title: "PHONE_HASH_EXPIRED"
description: "An invalid or expired `phone_code_hash` was provided."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_HASH_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

An invalid or expired `phone_code_hash` was provided.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.sendVerifyEmailCode()`](/reference/telegram/functions/account/send-verify-email-code/)

## Python error class

```python
from miniproto.errors import PhoneHashExpired
```

Public access: `miniproto.errors.PhoneHashExpired`.

[Schema sources](/reference/telegram/#provenance)
