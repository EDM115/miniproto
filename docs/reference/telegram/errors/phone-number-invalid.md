---
title: "PHONE_NUMBER_INVALID"
description: "The phone number is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_NUMBER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The phone number is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.changePhone()`](/reference/telegram/functions/account/change-phone/), [`account.sendChangePhoneCode()`](/reference/telegram/functions/account/send-change-phone-code/), [`account.sendVerifyEmailCode()`](/reference/telegram/functions/account/send-verify-email-code/), [`account.sendVerifyPhoneCode()`](/reference/telegram/functions/account/send-verify-phone-code/), [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/), [`account.verifyPhone()`](/reference/telegram/functions/account/verify-phone/), [`auth.cancelCode()`](/reference/telegram/functions/auth/cancel-code/), [`auth.checkPaidAuth()`](/reference/telegram/functions/auth/check-paid-auth/), `auth.checkPhone` (unavailable in this API snapshot), [`auth.reportMissingCode()`](/reference/telegram/functions/auth/report-missing-code/), [`auth.requestFirebaseSms()`](/reference/telegram/functions/auth/request-firebase-sms/), [`auth.resendCode()`](/reference/telegram/functions/auth/resend-code/), [`auth.resetLoginEmail()`](/reference/telegram/functions/auth/reset-login-email/), [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/), [`auth.signUp()`](/reference/telegram/functions/auth/sign-up/)

## Python error class

```python
from miniproto.errors import PhoneNumberInvalid
```

Public access: `miniproto.errors.PhoneNumberInvalid`.

[Schema sources](/reference/telegram/#provenance)
