---
title: "PHONE_CODE_EMPTY"
description: "phone_code is missing."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_CODE_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

phone_code is missing.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.changePhone()`](/reference/telegram/functions/account/change-phone/), [`account.confirmPhone()`](/reference/telegram/functions/account/confirm-phone/), [`account.sendVerifyEmailCode()`](/reference/telegram/functions/account/send-verify-email-code/), [`account.verifyPhone()`](/reference/telegram/functions/account/verify-phone/), [`auth.requestFirebaseSms()`](/reference/telegram/functions/auth/request-firebase-sms/), [`auth.resendCode()`](/reference/telegram/functions/auth/resend-code/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

## Python error class

```python
from miniproto.errors import PhoneCodeEmpty
```

Public access: `miniproto.errors.PhoneCodeEmpty`.

[Schema sources](/reference/telegram/#provenance)
