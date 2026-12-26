---
title: "account.emailVerifiedLogin"
description: "Telegram type account.emailVerifiedLogin returning account.EmailVerified."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.emailVerifiedLogin"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe1bb0d61"
---

## Signature

```tl
account.emailVerifiedLogin#e1bb0d61 email:string sent_code:auth.SentCode = account.EmailVerified;
```

## Result type

`account.EmailVerified`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| email | string | — | — |  |
| sent_code | auth.SentCode | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountEmailVerifiedLogin
```

Public access: `miniproto.raw.types.AccountEmailVerifiedLogin`.

## Result family

[`account.EmailVerified`](/reference/telegram/types/results/account-email-verified/)

## Relationships

- Result family: [`account.EmailVerified`](/reference/telegram/types/results/account-email-verified/)
- Related constructors: [`account.emailVerified`](/reference/telegram/types/account/email-verified/)
- Returned by: [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/)

[Schema sources](/reference/telegram/#provenance)
