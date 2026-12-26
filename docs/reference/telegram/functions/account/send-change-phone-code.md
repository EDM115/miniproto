---
title: "account.sendChangePhoneCode"
description: "Telegram function account.sendChangePhoneCode() returning auth.SentCode."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.sendChangePhoneCode"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x82574ae5"
---

## Signature

```tl
account.sendChangePhoneCode#82574ae5 phone_number:string settings:CodeSettings = auth.SentCode;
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
from miniproto.raw.functions import AccountSendChangePhoneCode
```

Public access: `miniproto.raw.functions.AccountSendChangePhoneCode`.

## Result family

[`auth.SentCode`](/reference/telegram/types/results/auth-sent-code/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PHONE_NUMBER_BANNED`](/reference/telegram/errors/phone-number-banned/) | The provided phone number is banned from telegram. |
| 400 | [`PHONE_NUMBER_INVALID`](/reference/telegram/errors/phone-number-invalid/) | The phone number is invalid. |
| 400 | [`PHONE_NUMBER_OCCUPIED`](/reference/telegram/errors/phone-number-occupied/) | The phone number is already in use. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 406 | [`FRESH_CHANGE_PHONE_FORBIDDEN`](/reference/telegram/errors/fresh-change-phone-forbidden/) | You can't change phone number right after logging in, please wait at least 24 hours. |
| 406 | [`PHONE_NUMBER_INVALID`](/reference/telegram/errors/phone-number-invalid-406/) | The phone number is invalid. |

## Accepted types

[`CodeSettings`](/reference/telegram/types/results/code-settings/)
Known selected constructors: [`codeSettings`](/reference/telegram/types/base/code-settings/)

## Returned types

[`auth.SentCode`](/reference/telegram/types/results/auth-sent-code/)
Known selected constructors: [`auth.sentCode`](/reference/telegram/types/auth/sent-code/), [`auth.sentCodePaymentRequired`](/reference/telegram/types/auth/sent-code-payment-required/), [`auth.sentCodeSuccess`](/reference/telegram/types/auth/sent-code-success/)

## Related methods

[`account.sendConfirmPhoneCode()`](/reference/telegram/functions/account/send-confirm-phone-code/), [`account.sendVerifyPhoneCode()`](/reference/telegram/functions/account/send-verify-phone-code/), [`auth.checkPaidAuth()`](/reference/telegram/functions/auth/check-paid-auth/), [`auth.resendCode()`](/reference/telegram/functions/auth/resend-code/), [`auth.resetLoginEmail()`](/reference/telegram/functions/auth/reset-login-email/), [`auth.sendCode()`](/reference/telegram/functions/auth/send-code/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
