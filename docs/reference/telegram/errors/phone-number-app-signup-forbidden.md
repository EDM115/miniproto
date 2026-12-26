---
title: "PHONE_NUMBER_APP_SIGNUP_FORBIDDEN"
description: "You can't sign up using this app."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_NUMBER_APP_SIGNUP_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't sign up using this app.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/)

## Python error class

```python
from miniproto.errors import PhoneNumberAppSignupForbidden
```

Public access: `miniproto.errors.PhoneNumberAppSignupForbidden`.

[Schema sources](/reference/telegram/#provenance)
