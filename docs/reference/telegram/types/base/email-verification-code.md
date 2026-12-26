---
title: "emailVerificationCode"
description: "Telegram type emailVerificationCode returning EmailVerification."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emailVerificationCode"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x922e55a9"
---

## Signature

```tl
emailVerificationCode#922e55a9 code:string = EmailVerification;
```

## Result type

`EmailVerification`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| code | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmailVerificationCode
```

Public access: `miniproto.raw.types.EmailVerificationCode`.

## Result family

[`EmailVerification`](/reference/telegram/types/results/email-verification/)

## Relationships

- Result family: [`EmailVerification`](/reference/telegram/types/results/email-verification/)
- Related constructors: [`emailVerificationApple`](/reference/telegram/types/base/email-verification-apple/), [`emailVerificationGoogle`](/reference/telegram/types/base/email-verification-google/)
- Accepted by: [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/)

[Schema sources](/reference/telegram/#provenance)
