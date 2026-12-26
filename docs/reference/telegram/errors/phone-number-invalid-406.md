---
title: "PHONE_NUMBER_INVALID"
description: "The phone number is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:PHONE_NUMBER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The phone number is invalid.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`account.changePhone()`](/reference/telegram/functions/account/change-phone/), [`account.sendChangePhoneCode()`](/reference/telegram/functions/account/send-change-phone-code/), [`auth.cancelCode()`](/reference/telegram/functions/auth/cancel-code/), `auth.checkPhone` (unavailable in this API snapshot), [`auth.resendCode()`](/reference/telegram/functions/auth/resend-code/), [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

## Python error class

```python
from miniproto.errors import PhoneNumberInvalid406
```

Public access: `miniproto.errors.PhoneNumberInvalid406`.

[Schema sources](/reference/telegram/#provenance)
