---
title: "account.sendVerifyPhoneCode"
description: "Telegram function account.sendVerifyPhoneCode() returning auth.SentCode."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.sendVerifyPhoneCode"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa5a356f9"
---

## Signature

```tl
account.sendVerifyPhoneCode#a5a356f9 phone_number:string settings:CodeSettings = auth.SentCode;
```

## Result type

`auth.SentCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone_number | string | — | — |  |
| settings | CodeSettings | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountSendVerifyPhoneCode
```

Public access: `miniproto.raw.functions.AccountSendVerifyPhoneCode`.

## Result family

[`auth.SentCode`](/reference/telegram/types/results/auth-sent-code/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PHONE_NUMBER_INVALID`](/reference/telegram/errors/phone-number-invalid/) | The phone number is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`CodeSettings`](/reference/telegram/types/results/code-settings/)
Known selected constructors: [`codeSettings`](/reference/telegram/types/base/code-settings/)

## Returned types

[`auth.SentCode`](/reference/telegram/types/results/auth-sent-code/)
Known selected constructors: [`auth.sentCode`](/reference/telegram/types/auth/sent-code/), [`auth.sentCodePaymentRequired`](/reference/telegram/types/auth/sent-code-payment-required/), [`auth.sentCodeSuccess`](/reference/telegram/types/auth/sent-code-success/)

## Related methods

[`account.sendChangePhoneCode()`](/reference/telegram/functions/account/send-change-phone-code/), [`account.sendConfirmPhoneCode()`](/reference/telegram/functions/account/send-confirm-phone-code/), [`auth.checkPaidAuth()`](/reference/telegram/functions/auth/check-paid-auth/), [`auth.resendCode()`](/reference/telegram/functions/auth/resend-code/), [`auth.resetLoginEmail()`](/reference/telegram/functions/auth/reset-login-email/), [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
