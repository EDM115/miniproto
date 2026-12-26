---
title: "emailVerifyPurposePassport"
description: "Telegram type emailVerifyPurposePassport returning EmailVerifyPurpose."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emailVerifyPurposePassport"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xbbf51685"
---

## Signature

```tl
emailVerifyPurposePassport#bbf51685 = EmailVerifyPurpose;
```

## Result type

`EmailVerifyPurpose`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import EmailVerifyPurposePassport
```

Public access: `miniproto.raw.types.EmailVerifyPurposePassport`.

## Result family

[`EmailVerifyPurpose`](/reference/telegram/types/results/email-verify-purpose/)

## Relationships

- Result family: [`EmailVerifyPurpose`](/reference/telegram/types/results/email-verify-purpose/)
- Related constructors: [`emailVerifyPurposeLoginChange`](/reference/telegram/types/base/email-verify-purpose-login-change/), [`emailVerifyPurposeLoginSetup`](/reference/telegram/types/base/email-verify-purpose-login-setup/)
- Accepted by: [`account.sendVerifyEmailCode()`](/reference/telegram/functions/account/send-verify-email-code/), [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/)

[Schema sources](/reference/telegram/#provenance)
