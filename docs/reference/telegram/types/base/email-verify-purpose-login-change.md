---
title: "emailVerifyPurposeLoginChange"
description: "Telegram type emailVerifyPurposeLoginChange returning EmailVerifyPurpose."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "emailVerifyPurposeLoginChange"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x527d22eb"
---

## Signature

```tl
emailVerifyPurposeLoginChange#527d22eb = EmailVerifyPurpose;
```

## Result type

`EmailVerifyPurpose`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import EmailVerifyPurposeLoginChange
```

Public access: `miniproto.raw.types.EmailVerifyPurposeLoginChange`.

## Result family

[`EmailVerifyPurpose`](/reference/telegram/types/results/email-verify-purpose/)

## Relationships

- Result family: [`EmailVerifyPurpose`](/reference/telegram/types/results/email-verify-purpose/)
- Related constructors: [`emailVerifyPurposeLoginSetup`](/reference/telegram/types/base/email-verify-purpose-login-setup/), [`emailVerifyPurposePassport`](/reference/telegram/types/base/email-verify-purpose-passport/)
- Accepted by: [`account.sendVerifyEmailCode()`](/reference/telegram/functions/account/send-verify-email-code/), [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/)

[Schema sources](/reference/telegram/#provenance)
