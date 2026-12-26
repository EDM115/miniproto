---
title: "emailVerifyPurposeLoginSetup"
description: "Telegram type emailVerifyPurposeLoginSetup returning EmailVerifyPurpose."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emailVerifyPurposeLoginSetup"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4345be73"
---

## Signature

```tl
emailVerifyPurposeLoginSetup#4345be73 phone_number:string phone_code_hash:string = EmailVerifyPurpose;
```

## Result type

`EmailVerifyPurpose`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone_number | string | — | — |  |
| phone_code_hash | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmailVerifyPurposeLoginSetup
```

Public access: `miniproto.raw.types.EmailVerifyPurposeLoginSetup`.

## Result family

[`EmailVerifyPurpose`](/reference/telegram/types/results/email-verify-purpose/)

## Relationships

- Result family: [`EmailVerifyPurpose`](/reference/telegram/types/results/email-verify-purpose/)
- Related constructors: [`emailVerifyPurposeLoginChange`](/reference/telegram/types/base/email-verify-purpose-login-change/), [`emailVerifyPurposePassport`](/reference/telegram/types/base/email-verify-purpose-passport/)
- Accepted by: [`account.sendVerifyEmailCode()`](/reference/telegram/functions/account/send-verify-email-code/), [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/)

[Schema sources](/reference/telegram/#provenance)
