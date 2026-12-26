---
title: "PHONE_CODE_EXPIRED"
description: "The phone code you provided has expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_CODE_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The phone code you provided has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.changePhone()`](/reference/telegram/functions/account/change-phone/), [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/), [`account.verifyPhone()`](/reference/telegram/functions/account/verify-phone/), [`auth.cancelCode()`](/reference/telegram/functions/auth/cancel-code/), [`auth.resendCode()`](/reference/telegram/functions/auth/resend-code/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

## Python error class

```python
from miniproto.errors import PhoneCodeExpired
```

Public access: `miniproto.errors.PhoneCodeExpired`.

[Schema sources](/reference/telegram/#provenance)
