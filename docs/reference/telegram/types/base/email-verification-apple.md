---
title: "emailVerificationApple"
description: "Telegram type emailVerificationApple returning EmailVerification."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emailVerificationApple"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x96d074fd"
---

## Signature

```tl
emailVerificationApple#96d074fd token:string = EmailVerification;
```

## Result type

`EmailVerification`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmailVerificationApple
```

Public access: `miniproto.raw.types.EmailVerificationApple`.

## Result family

[`EmailVerification`](/reference/telegram/types/results/email-verification/)

## Relationships

- Result family: [`EmailVerification`](/reference/telegram/types/results/email-verification/)
- Related constructors: [`emailVerificationCode`](/reference/telegram/types/base/email-verification-code/), [`emailVerificationGoogle`](/reference/telegram/types/base/email-verification-google/)
- Accepted by: [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/)

[Schema sources](/reference/telegram/#provenance)
