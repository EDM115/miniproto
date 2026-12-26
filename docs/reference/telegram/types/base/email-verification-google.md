---
title: "emailVerificationGoogle"
description: "Telegram type emailVerificationGoogle returning EmailVerification."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emailVerificationGoogle"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdb909ec2"
---

## Signature

```tl
emailVerificationGoogle#db909ec2 token:string = EmailVerification;
```

## Result type

`EmailVerification`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmailVerificationGoogle
```

Public access: `miniproto.raw.types.EmailVerificationGoogle`.

## Result family

[`EmailVerification`](/reference/telegram/types/results/email-verification/)

## Relationships

- Result family: [`EmailVerification`](/reference/telegram/types/results/email-verification/)
- Related constructors: [`emailVerificationApple`](/reference/telegram/types/base/email-verification-apple/), [`emailVerificationCode`](/reference/telegram/types/base/email-verification-code/)
- Accepted by: [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/), [`auth.signIn()`](/reference/telegram/functions/auth/sign-in/)

[Schema sources](/reference/telegram/#provenance)
