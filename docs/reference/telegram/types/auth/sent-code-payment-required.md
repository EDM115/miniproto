---
title: "auth.sentCodePaymentRequired"
description: "Telegram type auth.sentCodePaymentRequired returning auth.SentCode."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.sentCodePaymentRequired"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf8827ebf"
---

## Signature

```tl
auth.sentCodePaymentRequired#f8827ebf store_product:string phone_code_hash:string support_email_address:string support_email_subject:string premium_days:int currency:string amount:long = auth.SentCode;
```

## Result type

`auth.SentCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| store_product | string | — | — |  |
| phone_code_hash | string | — | — |  |
| support_email_address | string | — | — |  |
| support_email_subject | string | — | — |  |
| premium_days | int | — | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthSentCodePaymentRequired
```

Public access: `miniproto.raw.types.AuthSentCodePaymentRequired`.

## Result family

[`auth.SentCode`](/reference/telegram/types/results/auth-sent-code/)

## Relationships

- Result family: [`auth.SentCode`](/reference/telegram/types/results/auth-sent-code/)
- Related constructors: [`auth.sentCode`](/reference/telegram/types/auth/sent-code/), [`auth.sentCodeSuccess`](/reference/telegram/types/auth/sent-code-success/)
- Accepted by: [`account.emailVerifiedLogin`](/reference/telegram/types/account/email-verified-login/), [`updateSentPhoneCode`](/reference/telegram/types/base/update-sent-phone-code/)
- Returned by: [`account.sendChangePhoneCode()`](/reference/telegram/functions/account/send-change-phone-code/), [`account.sendConfirmPhoneCode()`](/reference/telegram/functions/account/send-confirm-phone-code/), [`account.sendVerifyPhoneCode()`](/reference/telegram/functions/account/send-verify-phone-code/), [`auth.checkPaidAuth()`](/reference/telegram/functions/auth/check-paid-auth/), [`auth.resendCode()`](/reference/telegram/functions/auth/resend-code/), [`auth.resetLoginEmail()`](/reference/telegram/functions/auth/reset-login-email/), [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/)

[Schema sources](/reference/telegram/#provenance)
