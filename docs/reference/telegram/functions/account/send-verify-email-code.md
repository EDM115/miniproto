---
title: "account.sendVerifyEmailCode"
description: "Telegram function account.sendVerifyEmailCode() returning account.SentEmailCode."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.sendVerifyEmailCode"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x98e037bb"
---

## Signature

```tl
account.sendVerifyEmailCode#98e037bb purpose:EmailVerifyPurpose email:string = account.SentEmailCode;
```

## Result type

`account.SentEmailCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| purpose | EmailVerifyPurpose | — | — |  |
| email | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountSendVerifyEmailCode
```

Public access: `miniproto.raw.functions.AccountSendVerifyEmailCode`.

## Result family

[`account.SentEmailCode`](/reference/telegram/types/results/account-sent-email-code/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`EMAIL_INVALID`](/reference/telegram/errors/email-invalid/) | The specified email is invalid. |
| 400 | [`EMAIL_NOT_ALLOWED`](/reference/telegram/errors/email-not-allowed/) | The specified email cannot be used to complete the operation. |
| 400 | [`EMAIL_NOT_SETUP`](/reference/telegram/errors/email-not-setup/) | In order to change the login email with emailVerifyPurposeLoginChange, an existing login email must already be set using emailVerifyPurposeLoginSetup. |
| 400 | [`PHONE_CODE_EMPTY`](/reference/telegram/errors/phone-code-empty/) | phone_code is missing. |
| 400 | [`PHONE_HASH_EXPIRED`](/reference/telegram/errors/phone-hash-expired/) | An invalid or expired `phone_code_hash` was provided. |
| 400 | [`PHONE_NUMBER_INVALID`](/reference/telegram/errors/phone-number-invalid/) | The phone number is invalid. |

## Accepted types

[`EmailVerifyPurpose`](/reference/telegram/types/results/email-verify-purpose/)
Known selected constructors: [`emailVerifyPurposeLoginChange`](/reference/telegram/types/base/email-verify-purpose-login-change/), [`emailVerifyPurposeLoginSetup`](/reference/telegram/types/base/email-verify-purpose-login-setup/), [`emailVerifyPurposePassport`](/reference/telegram/types/base/email-verify-purpose-passport/)

## Returned types

[`account.SentEmailCode`](/reference/telegram/types/results/account-sent-email-code/)
Known selected constructors: [`account.sentEmailCode`](/reference/telegram/types/account/sent-email-code/)

## Related methods

[`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)
