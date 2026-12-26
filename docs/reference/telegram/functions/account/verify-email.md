---
title: "account.verifyEmail"
description: "Telegram function account.verifyEmail() returning account.EmailVerified."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.verifyEmail"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x032da4cf"
---

## Signature

```tl
account.verifyEmail#032da4cf purpose:EmailVerifyPurpose verification:EmailVerification = account.EmailVerified;
```

## Result type

`account.EmailVerified`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| purpose | EmailVerifyPurpose | — | — |  |
| verification | EmailVerification | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountVerifyEmail
```

Public access: `miniproto.raw.functions.AccountVerifyEmail`.

## Result family

[`account.EmailVerified`](/reference/telegram/types/results/account-email-verified/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CODE_INVALID`](/reference/telegram/errors/code-invalid/) | Code invalid. |
| 400 | [`EMAIL_INVALID`](/reference/telegram/errors/email-invalid/) | The specified email is invalid. |
| 400 | [`EMAIL_NOT_ALLOWED`](/reference/telegram/errors/email-not-allowed/) | The specified email cannot be used to complete the operation. |
| 400 | [`EMAIL_VERIFY_EXPIRED`](/reference/telegram/errors/email-verify-expired/) | The verification email has expired. |
| 400 | [`PHONE_CODE_EXPIRED`](/reference/telegram/errors/phone-code-expired/) | The phone code you provided has expired. |
| 400 | [`PHONE_NUMBER_INVALID`](/reference/telegram/errors/phone-number-invalid/) | The phone number is invalid. |

## Accepted types

[`EmailVerification`](/reference/telegram/types/results/email-verification/), [`EmailVerifyPurpose`](/reference/telegram/types/results/email-verify-purpose/)
Known selected constructors: [`emailVerificationApple`](/reference/telegram/types/base/email-verification-apple/), [`emailVerificationCode`](/reference/telegram/types/base/email-verification-code/), [`emailVerificationGoogle`](/reference/telegram/types/base/email-verification-google/), [`emailVerifyPurposeLoginChange`](/reference/telegram/types/base/email-verify-purpose-login-change/), [`emailVerifyPurposeLoginSetup`](/reference/telegram/types/base/email-verify-purpose-login-setup/), [`emailVerifyPurposePassport`](/reference/telegram/types/base/email-verify-purpose-passport/)

## Returned types

[`account.EmailVerified`](/reference/telegram/types/results/account-email-verified/)
Known selected constructors: [`account.emailVerified`](/reference/telegram/types/account/email-verified/), [`account.emailVerifiedLogin`](/reference/telegram/types/account/email-verified-login/)

## Related methods

[`account.sendVerifyEmailCode()`](/reference/telegram/functions/account/send-verify-email-code/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)
