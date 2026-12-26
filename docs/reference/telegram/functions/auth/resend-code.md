---
title: "auth.resendCode"
description: "Telegram function auth.resendCode() returning auth.SentCode."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "auth.resendCode"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcae47523"
---

## Signature

```tl
auth.resendCode#cae47523 flags:# phone_number:string phone_code_hash:string reason:flags.0?string = auth.SentCode;
```

## Result type

`auth.SentCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| phone_number | string | — | — |  |
| phone_code_hash | string | — | — |  |
| reason | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| reason | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AuthResendCode
```

Public access: `miniproto.raw.functions.AuthResendCode`.

## Result family

[`auth.SentCode`](/reference/telegram/types/results/auth-sent-code/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`EMAIL_INSTALL_MISSING`](/reference/telegram/errors/email-install-missing/) | Attempting to send a code to the recovery email, but no email is configured. |
| 400 | [`PHONE_CODE_EMPTY`](/reference/telegram/errors/phone-code-empty/) | phone_code is missing. |
| 400 | [`PHONE_CODE_EXPIRED`](/reference/telegram/errors/phone-code-expired/) | The phone code you provided has expired. |
| 400 | [`PHONE_CODE_HASH_EMPTY`](/reference/telegram/errors/phone-code-hash-empty/) | phone_code_hash is missing. |
| 400 | [`PHONE_NUMBER_INVALID`](/reference/telegram/errors/phone-number-invalid/) | The phone number is invalid. |
| 406 | [`PHONE_NUMBER_INVALID`](/reference/telegram/errors/phone-number-invalid-406/) | The phone number is invalid. |
| 406 | [`SEND_CODE_UNAVAILABLE`](/reference/telegram/errors/send-code-unavailable/) | Returned when all available options for this type of number were already used (e.g. flash-call, then SMS, then this error might be returned to trigger a second resend). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.SentCode`](/reference/telegram/types/results/auth-sent-code/)
Known selected constructors: [`auth.sentCode`](/reference/telegram/types/auth/sent-code/), [`auth.sentCodePaymentRequired`](/reference/telegram/types/auth/sent-code-payment-required/), [`auth.sentCodeSuccess`](/reference/telegram/types/auth/sent-code-success/)

## Related methods

[`account.sendChangePhoneCode()`](/reference/telegram/functions/account/send-change-phone-code/), [`account.sendConfirmPhoneCode()`](/reference/telegram/functions/account/send-confirm-phone-code/), [`account.sendVerifyPhoneCode()`](/reference/telegram/functions/account/send-verify-phone-code/), [`auth.checkPaidAuth()`](/reference/telegram/functions/auth/check-paid-auth/), [`auth.resetLoginEmail()`](/reference/telegram/functions/auth/reset-login-email/), [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)
