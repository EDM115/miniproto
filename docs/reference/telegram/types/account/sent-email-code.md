---
title: "account.sentEmailCode"
description: "Telegram type account.sentEmailCode returning account.SentEmailCode."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.sentEmailCode"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x811f854f"
---

## Signature

```tl
account.sentEmailCode#811f854f email_pattern:string length:int = account.SentEmailCode;
```

## Result type

`account.SentEmailCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| email_pattern | string | — | — |  |
| length | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountSentEmailCode
```

Public access: `miniproto.raw.types.AccountSentEmailCode`.

## Result family

[`account.SentEmailCode`](/reference/telegram/types/results/account-sent-email-code/)

## Relationships

- Result family: [`account.SentEmailCode`](/reference/telegram/types/results/account-sent-email-code/)
- Returned by: [`account.sendVerifyEmailCode()`](/reference/telegram/functions/account/send-verify-email-code/)

[Schema sources](/reference/telegram/#provenance)
