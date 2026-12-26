---
title: "PHONE_CODE_INVALID"
description: "The provided phone code is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_CODE_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided phone code is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.changePhone()`](/reference/telegram/functions/account/change-phone/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

## Python error class

```python
from miniproto.errors import PhoneCodeInvalid
```

Public access: `miniproto.errors.PhoneCodeInvalid`.

[Schema sources](/reference/telegram/#provenance)
