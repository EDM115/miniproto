---
title: "account.emailVerified"
description: "Telegram type account.emailVerified returning account.EmailVerified."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.emailVerified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2b96cd1b"
---

## Signature

```tl
account.emailVerified#2b96cd1b email:string = account.EmailVerified;
```

## Result type

`account.EmailVerified`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| email | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountEmailVerified
```

Public access: `miniproto.raw.types.AccountEmailVerified`.

## Result family

[`account.EmailVerified`](/reference/telegram/types/results/account-email-verified/)

## Relationships

- Result family: [`account.EmailVerified`](/reference/telegram/types/results/account-email-verified/)
- Related constructors: [`account.emailVerifiedLogin`](/reference/telegram/types/account/email-verified-login/)
- Returned by: [`account.verifyEmail()`](/reference/telegram/functions/account/verify-email/)

[Schema sources](/reference/telegram/#provenance)
